// API endpoint and response field names may need adjustment to match your backend.
document.addEventListener("DOMContentLoaded", async ()=>{
  if(!getToken()){ location.href = "/login"; return; }
  try{
    // Starter connection: inspect your API response in the browser console.
    // Add rendering logic after confirming the exact response schema.
    const data = await apiRequest(API.report+`/summary`);
    console.log("reports API response:", data);
    const rows = document.getElementById("dataRows");
    if(rows && Array.isArray(data) && data.length===0) rows.innerHTML='<tr><td colspan="8" class="empty-state">No records found.</td></tr>';

    const accounts = await apiRequest(API.report+`/account`);
    console.log("account report API response:", accounts);
    accounts.slice(0,1).forEach(account => {
      document.getElementById("acctType").textContent = account.account_type;
      document.getElementById("acctBalance").textContent = account.total_income;
    });

  }catch(error){
    console.error("reports load failed:", error);
    const rows=document.getElementById("dataRows");
    if(rows) rows.innerHTML=`<tr><td colspan="8" class="text-danger text-center py-4">${error.message}</td></tr>`;
  }
});
