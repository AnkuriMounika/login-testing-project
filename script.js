function validateLogin() {
  let username = document.getElementById("username").value;
  let password = document.getElementById("password").value;
  let message = document.getElementById("message");

  // Test Case 1: Empty fields
  if (username === "" || password === "") {
    message.innerText = "Fields cannot be empty";
    message.style.color = "red";
    return false;
  }
    // Test Case: Short password
  if (password.length < 4) {
    message.innerText = "Password must be at least 4 characters";
    message.style.color = "red";
    return false;
  }

  // Test Case 2: Valid credentials
  if (username === "admin" && password === "1234") {
    message.innerText = "Login Successful";
    message.style.color = "green";
    // NEW CODE (clear fields)
    document.getElementById("username").value = "";
    document.getElementById("password").value = "";
    return false;
    
  }
  
  // Test Case 3: Invalid credentials
  else {
    message.innerText = "Invalid Username or Password";
    message.style.color = "red";
    return false;
  }
}