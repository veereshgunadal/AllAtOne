// API endpoint and response field names may need adjustment to match your backend.
document.getElementById("accountForm").addEventListener("submit", async function (event) {
  event.preventDefault();

  const accountData ={
    //user_id : document.getElementById("user_id").value,
    account_name : document.getElementById("account_name").value,
    account_type : document.getElementById("account_type").value,
    opening_balance_paise : Number(document.getElementById("balance").value),
    opening_date : document.getElementById("opening_date").value || null,
    credit_limit_paise : Number(document.getElementById("credit_limit").value)
  }
  console.log("account request payload ", accountData);
  try{
    const options = {
      method : "POST",
      body : JSON.stringify(accountData)         
    }
    const response = await apiRequest(API.accounts, options);
    console.log("success ", response)

    alert("Account created successfully");
    document.getElementById("accountForm").reset();

  }
  catch(error) {
      console.error(error);
      alert("Server connection failed");
  }
  
})

document.addEventListener("DOMContentLoaded", async ()=>{
  if(!getToken()){ location.href = "/login"; return; }
  try{
    // Starter connection: inspect your API response in the browser console.
    // Add rendering logic after confirming the exact response schema.
    const data = await apiRequest(API.accounts);
    console.log("accounts API response:", data);
    const rows = document.getElementById("dataRows");
    if(rows && Array.isArray(data) && data.length===0)
      { rows.innerHTML='<tr><td colspan="8" class="empty-state">No records found.</td></tr>'};
    data.forEach(d => {
      const row = `
      <tr>
          <td>${d.account_name}</td>
          <td>${d.account_type}</td>
          <td>${d.opening_balance_paise}</td>
          <td>${d.is_active}</td>
      </tr>`;
      rows.innerHTML += row;
    });
  }catch(error){
    console.error("accounts load failed:", error);
    const rows=document.getElementById("dataRows");
    if(rows) rows.innerHTML=`<tr><td colspan="8" class="text-danger text-center py-4">${error.message}</td></tr>`;
  }
});

