function closeNotifRegister(){
    let errorDj = document.getElementById("errorRegisterDj");

    errorDj.innerHTML = ""
}

function preventString() {
    const regex = /[0-9.]+/;
    if (!regex.test(event.key) && event.key != "Backspace" && event.key != "Delete") {
        event.preventDefault();
    }
}