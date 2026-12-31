// API endpoint and response field names may need adjustment to match your backend.
document.addEventListener("DOMContentLoaded", async ()=>{
  if(!getToken()){ location.href = "/login"; return; }
  try{
    // Starter connection: inspect your API response in the browser console.
    // Add rendering logic after confirming the exact response schema.
    const data = await apiRequest(API.summary);
    console.log("dashboard API response:", data);
    const rows = document.getElementById("dataRows");
    if(rows && Array.isArray(data) && data.length===0) rows.innerHTML='<tr><td colspan="8" class="empty-state">No records found.</td></tr>';
    console.log("summary", data);
    document.getElementById("totalBalance").textContent = money(data.total_balance * 100);
    document.getElementById("monthIncome").textContent = money(data.total_income * 100);
    document.getElementById("monthExpense").textContent = money(data.total_expense * 100);
    document.getElementById("monthNet").textContent = money(data.net_this_month * 100);

    const transactions = await apiRequest(API.transactions);
    console.log("recent transactions : ", transactions);

    const tablerows = document.getElementById("recentTransaction");
    if(rows && Array.isArray(data) && data.length===0) rows.innerHTML='<tr><td colspan="8" class="empty-state">No records found.</td></tr>';

    tablerows.innerHTML = "";
    transactions.slice(0,2).forEach(transaction => {
      const row = `
      <tr>
       <td>${transaction.transaction_date}</td>
       <td>${transaction.description}</td>
       <td>${transaction.transaction_type}</td>
       <td>${transaction.category_name}</td>
       <td>${transaction.account_type}</td>
       <td>${transaction.amount_paise}</td>
      </tr>
      `
      tablerows.innerHTML += row;
    });


  }catch(error){
    console.error("dashboard load failed:", error);
    const rows=document.getElementById("dataRows");
    if(rows) rows.innerHTML=`<tr><td colspan="8" class="text-danger text-center py-4">${error.message}</td></tr>`;
  }
});

document.addEventListener("DOMContextLoaded", loadCategories());