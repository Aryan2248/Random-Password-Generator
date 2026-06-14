function copyPassword() {

    let password =
        document.getElementById("password");

    navigator.clipboard.writeText(
        password.value
    );

    alert("Password Copied!");
}