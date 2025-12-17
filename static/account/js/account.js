
$(document).on("click", "#openLoginPopup", function () {
    
    $.ajax({
        url: loginUrl,
        type: "GET",
        headers: { "X-Requested-With": "XMLHttpRequest" },
        success: function (data) {
       
            $("#loginPopupContent").html(data.html);

            $("#loginPopupModal").modal("show"); 
            
            
        }
    });
});

$(document).on('click','#openForgotPopup',function(){
    let forgoturl = $(this).data("url");
    $.ajax({
        url:forgoturl,
        type:"GET",
        headers:{"X-Requested-With":"XMLHttpRequest"},
        success:function(data){
            $('#loginPopupContent').html(data.html);

            $("#loginPopupModal").modal("show");

        }
    })
})


$(document).on("click", "#openSignupPopup", function () {
    let signurl = $(this).data("url");
    
    $.ajax({
        url: signurl,
        type: "GET",
        headers: { "X-Requested-With": "XMLHttpRequest" },
        success: function (data) {
       
            $("#loginPopupContent").html(data.html);
            $("#loginPopupModal").modal("show"); 
            
            
        }
    });
});

// SUBMIT LOGIN FORM (POST VIA AJAX)
$(document).on("submit", "#loginbox form", function (e) {
    e.preventDefault();
       
    $.ajax({
        url: loginUrl,
        type: "POST",
        data: $(this).serialize(),
        headers: { "X-Requested-With": "XMLHttpRequest" },

        success: function (res) {
            // If validation fails → re-render form with errors
           
            if (!res.success) {

                $("#loginPopupContent").html(res.html);
                return;
            }

            // SUCCESS → redirect
            window.location.href = res.redirect;
        }
    });
});
// SUBMIT FORGOT FORM (POST VIA AJAX)
$(document).on("submit", "#forgotbox form", function (e) {
    e.preventDefault();
    let forgoturl = $(this).attr("action");
    $.ajax({
        url: forgoturl,
        type: "POST",
        data: $(this).serialize(),
        headers: { "X-Requested-With": "XMLHttpRequest" },

        success: function (res) {
            // If validation fails → re-render form with errors
           
            if (!res.success) {
                
                $("#loginPopupContent").html(res.html);
                return;
            }

            // SUCCESS → redirect
            window.location.href = res.redirect;
        }
    });
});
// SUBMIT SIGNUP FORM (POST VIA AJAX)
$(document).on("submit", "#signupbox form", function (e) {
    e.preventDefault();
    
    $.ajax({
        url: signupUrl,
        type: "POST",
        data: $(this).serialize(),
        headers: { "X-Requested-With": "XMLHttpRequest" },

        success: function (res) {
            // If validation fails → re-render form with errors
            if (!res.success) {
                $("#loginPopupContent").html(res.html);
                return;
            }
            // SUCCESS → redirect
            window.location.href = res.redirect;
        }
    });
});

