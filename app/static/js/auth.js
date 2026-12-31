document.addEventListener("DOMContentLoaded",()=>{
  const loginForm=document.getElementById("loginForm");
  if(loginForm) loginForm.addEventListener("submit",async e=>{
    e.preventDefault();
    const message=document.getElementById("loginMessage"); message.textContent="";
    try{
      // Adjust payload keys and response token key to match your login schema.
      const data=await apiRequest(API.login,{method:"POST",body:JSON.stringify({
        user_id:document.getElementById("user_id").value,
        username:document.getElementById("username").value,
        password:document.getElementById("password").value
      })});
      const token= data.access_token || data;
      if(!token) throw new Error("Login succeeded but no access_token/token was found in the response.");
      sessionStorage.setItem(TOKEN_KEY,token);
      console.log("access_token", token)
      location.href="/dashboard";
    }catch(err){message.textContent=err.message;}
  });
  const registerForm=document.getElementById("registerForm");
  if(registerForm) registerForm.addEventListener("submit",async e=>{
    e.preventDefault();
    const message=document.getElementById("registerMessage");message.textContent="";
    try{
      const response = await apiRequest(API.register,{method:"POST",body:JSON.stringify({
        username:document.getElementById("username").value,
        email:document.getElementById("email").value,
        password:document.getElementById("password").value
      })});
      const user_id = response.user_id;
      alert("Account created. Please sign in. Your user_id is :", response);
      //location.href="/login";
    }catch(err){message.textContent=err.message;}
  });
});
