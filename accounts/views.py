from django.shortcuts import render
from django.views.generic import TemplateView
from django.http import JsonResponse
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login as auth_login
from accounts.form import SignupForm,LoginForm,ForgotForm
from django.contrib.auth import login,authenticate,logout
from django.urls import reverse_lazy
from django.views.generic.edit import FormView
from django.contrib import messages
from django.shortcuts import redirect
from django.views import View
from django.views import View
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib import messages
from django.urls import reverse_lazy
# class AjaxLoginView(View):
#     def post(self, request):
#         email = request.POST.get("email")
#         password = request.POST.get("password")

#         user = authenticate(request, username=email, password=password)

#         if user is not None:
#             login(request, user)

#             # Store Django message
#             messages.success(request, "login_success")

#             return JsonResponse({
#                 "status": "success",
#                 "message": "login_success"
#             })

#         messages.error(request, "Invalid email or password. Please try again.")

#         return JsonResponse({
#             "status": "error",
#             "message": "Invalid email or password. Please try again."
#         })



class SignupView(FormView):
    template_name = 'accounts/signup.html'
    form_class = SignupForm
    success_url = reverse_lazy('index')

    # AJAX GET → Return form HTML
    def get(self, request, *args, **kwargs):
        if request.headers.get("X-Requested-With") == "XMLHttpRequest":
            html = render(
                request,
                self.template_name,
                {"form": self.form_class()}
            ).content.decode("utf-8")
            return JsonResponse({"html": html})
        return super().get(request, *args, **kwargs)

    # AJAX POST → SUCCESS
    def form_valid(self, form):
        user = form.save()
        login(self.request, user)

        messages.success(
            self.request,
            "Signup completed successfully|Account Created|#6610f2|#6610f2|fa-user-check"
        )

        return JsonResponse({
            "success": True,
            "redirect": str(self.success_url)
        })

    # AJAX POST → INVALID
    def form_invalid(self, form):
        html = render(
            self.request,
            self.template_name,
            {"form": form}
        ).content.decode("utf-8")

        return JsonResponse({
            "success": False,
            "html": html
        })
 
class LoginView(FormView):
    template_name = "accounts/login.html"
    form_class = LoginForm
    success_url = reverse_lazy('index')

    # AJAX GET → Return form HTML only
    def get(self, request, *args, **kwargs):
        if request.headers.get("X-Requested-With") == "XMLHttpRequest":
            html = render(request, self.template_name, {"form": LoginForm()}).content.decode("utf-8")
            return JsonResponse({"html": html})
        return super().get(request, *args, **kwargs)

    # AJAX POST → Validate & return JSON
    def form_valid(self, form):
        user = form.cleaned_data.get('user')
        login(self.request, user)
        if user.is_superuser or user.is_staff:
            return JsonResponse({"success": True, "redirect": reverse_lazy("dashboard")})
        else:
            return JsonResponse({"success": True, "redirect": reverse_lazy("index")})

    def form_invalid(self, form):
        # Return form HTML WITH ERROR MESSAGES
        html = render(self.request, self.template_name, {"form": form}).content.decode("utf-8")
        return JsonResponse({"success": False, "html": html})
from django.views.generic.edit import FormView
from django.http import JsonResponse
from django.shortcuts import render
from django.urls import reverse_lazy

class ForgotView(FormView):
    template_name = "accounts/forgot.html"
    form_class = ForgotForm
    success_url = reverse_lazy("index")

    def get(self, request, *args, **kwargs):
        if request.META.get("HTTP_X_REQUESTED_WITH") == "XMLHttpRequest":
            html = render(
                request,
                self.template_name,
                {"form": ForgotForm()}
            ).content.decode("utf-8")

            return JsonResponse({"html": html})

        return super().get(request, *args, **kwargs)

    def form_valid(self, form):
        user = form.cleaned_data.get("user")
        new_password = form.cleaned_data.get("new_password")

        if not user or not new_password:
            return self.form_invalid(form)

        # ✅ SET NEW PASSWORD
        user.set_password(new_password)
        user.save()

        # Redirect logic (kept same as your format)
        if user.is_superuser or user.is_staff:
            redirect_url = reverse_lazy("dashboard")
        else:
            redirect_url = reverse_lazy("index")

        return JsonResponse({
            "success": True,
            "redirect": redirect_url
        })

    def form_invalid(self, form):
        html = render(
            self.request,
            self.template_name,
            {"form": form}
        ).content.decode("utf-8")

        return JsonResponse({
            "success": False,
            "html": html
        })

class LogoutView(View):
    def get(self, request):
        logout(request)
        messages.success(request, "Logged out successfully|Goodbye!|#0d6efd|#0d6efd|fa-right-from-bracket")

        return redirect("index")