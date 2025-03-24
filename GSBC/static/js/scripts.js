function closeNotifRegister(){
    let errorDj = document.getElementById("errorRegisterDj");

    errorDj.innerHTML = ""
}

function preventString() {
    const regex = /[0-9\s.-]/;
    if (!regex.test(event.key) && event.key != "Backspace" && event.key != "Delete" && event.key != "ArrowLeft" && event.key != "ArrowRight") {
        if (!event.ctrlKey) {
            event.preventDefault();
        }
    }
}