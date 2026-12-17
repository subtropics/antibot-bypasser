if (window.find("We're checking your browser. This page will load automatically.") && document.querySelector(".ko-kp") && window.localStorage.getItem("wait-ks") == null) { window.localStorage.setItem("wait-ks", "yes") }
else {
    window.localStorage.removeItem("wait-ks");
    browser.runtime.sendMessage({ body: document.body.outerHTML });
}