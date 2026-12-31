// API endpoint and response field names may need adjustment to match your backend.
document.addEventListener("DOMContentLoaded", async ()=>{
  if(!getToken()){ location.href = "/login"; return; }
  try{
    // Starter connection: inspect your API response in the browser console.
    // Add rendering logic after confirming the exact response schema.
    const data = await apiRequest(API.recurring);
    console.log("recurring API response:", data);
    const rows = document.getElementById("dataRows");
    
    data.forEach(d => {
      const row = `
      <tr>
       <td>${d.categories_id}</td>
       <td>${d.transaction_type}</td>
       <td>${d.frequecy}</td>
       <td>${d.next_due_date}</td>
       <td>${d.amount_paise}</td>
       <td>${d.is_active}</td>
      </tr>
      `;
      rows.innerHTML += row;
    });
    
  }catch(error){
    console.error("recurring load failed:", error);
    const rows=document.getElementById("dataRows");
    if(rows) rows.innerHTML=`<tr><td colspan="8" class="text-danger text-center py-4">${error.message}</td></tr>`;
  }
});

document.getElementById("recurringtransactionForm").addEventListener("submit", async function (event){
  event.preventDefault();

  const requestData = {
    user_id : document.getElementById("user_id").value,
    account_id : document.getElementById("account_id").value,
    categories_id : document.getElementById("categories_id").value,
    amount_paise : document.getElementById("amount_paise").value,
    transaction_type : document.getElementById("transaction_type").value,
    transaction_date : document.getElementById("transaction_date").value,
    frequency : document.getElementById("frequency").value,
    start_date : document.getElementById("start_date").value,
    next_due_date : document.getElementById("next_due_date").value,
    end_date : document.getElementById("end_date").value,
    status : document.getElementById("status").value,
  }

  try{
    const options = {
      method : "POST",
      body : JSON.stringify(requestData)
    }

    const response = await apiRequest(API.recurring, options);
    console.log("Transaction creation response : ", response)
    alert("transaction creation successfully");
  }
  catch (error){
    console.error(error);
    alert("transaction creation failed");
  }

})

async function loadAccounts() {
  try{
    const accounts = await apiRequest(API.accounts);
    const dropdown = document.getElementById("account_id");

    accounts.forEach(account => {
      const option = document.createElement("option");
      option.value = account.account_id;
      option.textContent = account.account_type;
      dropdown.appendChild(option);
    });
  }
  catch (error){
    console(error);
    alert("account loading failed");
  }
  
};

async function loadCategories() {
  try{
    const categories = await apiRequest(API.categories);
    const dropdown = document.getElementById("categories_id");
    categories.forEach(category => {
      const option = document.createElement("option");
      option.value = category.categories_id;
      option.textContent = category.category_name;
      dropdown.appendChild(option);
    });

  }
  catch (error){
    console(error);
    alert("account loading failed");
  }
};

async function initPage() {
  loadAccounts();
  loadCategories();
};
document.addEventListener("DOMContentLoaded", initPage);