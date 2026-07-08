(function() {
    "use strict";

    function getCsrfToken() {
        const meta = document.querySelector("meta[name='csrf-token']");
        return meta ? meta.getAttribute("content") : "";
    }

    function postCart(url, body) {
        return fetch(url, {
            method: "POST",
            headers: {
                "X-Requested-With": "XMLHttpRequest",
                "X-CSRFToken": getCsrfToken(),

            },
            body: body,
        }).then(function(response) {     
            return response.json().then(function(data) {
                return { ok: response.ok, data: data };
            });
        });
    };  
    
});  