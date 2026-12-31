// API endpoint and response field names may need adjustment to match your backend.
document.addEventListener("DOMContentLoaded", async ()=>{
  console.log("get");
  if(!getToken()){ location.href = "/login"; return; }
  try{
    // Starter connection: inspect your API response in the browser console.
    // Add rendering logic after confirming the exact response schema.
    const data = await apiRequest(API.paymentMethods);
    console.log("payment-methods API response:", data);
    const rows = document.getElementById("dataRows");
    
    data.forEach(d => {
      const row = `
      <tr>
       <td>${d.method_name}</td>
       <td>${d.method_type}</td>
       <td>${d.account_id}</td>
       <td>${d.is_active}</td>
      </tr>
      `;
      rows.innerHTML += row;
    });

  }catch(error){
    console.error("payment-methods load failed:", error);
    const rows=document.getElementById("dataRows");
    if(rows) rows.innerHTML=`<tr><td colspan="8" class="text-danger text-center py-4">${error.message}</td></tr>`;
  }
});

console.log("page loadded");
document.getElementById("paymentmethodForm").addEventListener("submit", async function (event) {
  event.preventDefault();
  const requestData = {
    user_id : document.getElementById("user_id").value,
    method_name : document.getElementById("method_name").value,
    method_type : document.getElementById("method_type").value
  }
  console.log("abc");
  try{
    const options = {
      method : "POST",
      body : JSON.stringify(requestData)
    }
  
    const response = await apiRequest(API.paymentMethods, options);
    console.log("Payment Method creation response success");
    console.log("Payment Method creation response  ", response)
    alert("creation success");
  }
  catch (error){
    console.error("categories creation failed:", error);
    alert("creation fail");
  }
  
});


