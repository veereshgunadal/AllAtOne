// API endpoint and response field names may need adjustment to match your backend.


document.getElementById("transactionForm").addEventListener("submit", async function (event){
  event.preventDefault();

  const requestData = {
    user_id : document.getElementById("user_id").value,
    account_id : document.getElementById("account_id").value || null,
    categories_id : document.getElementById("categories_id").value || null,
    amount_paise : document.getElementById("amount_paise").value,
    transaction_type : document.getElementById("transaction_type").value,
    transaction_date : document.getElementById("transaction_date").value,
    description : document.getElementById("description").value,
    reference_number : document.getElementById("reference_number").value,
    payment_method_id : document.getElementById("user_id").value,
    notes : document.getElementById("notes").value,
    status : document.getElementById("status").value,
  }

  try{
    const options = {
      method : "POST",
      body : JSON.stringify(requestData)
    }

    const response = await apiRequest(API.transactions, options);
    console.log("Transaction creation response : ", response)
    alert("transaction creation successfully");
  }
  catch (error){
    console.error(error);
    alert("transaction creation failed");
  }

})

document.addEventListener("DOMContentLoaded", async ()=>{
  if(!getToken()){ location.href = "/login"; return; }
  try{
    // Starter connection: inspect your API response in the browser console.
    // Add rendering logic after confirming the exact response schema.
    const data = await apiRequest(API.transactions);
    console.log("transactions API response:", data);
    const rows = document.getElementById("dataRows");
    
    
    // below line present in common.js
    // if(rows && Array.isArray(data) && data.length===0) rows.innerHTML='<tr><td colspan="8" class="empty-state">No records found.</td></tr>';

     data.forEach(d => {
      const row = `
      <tr>
       <td>${d.transaction_date}</td>
       <td>${d.description}</td>
       <td>${d.transaction_type}</td>
       <td>${d.account_type}</td>
       <td>${d.category_name}</td>
       <td>${d.amount_paise}</td>
      </tr>
      `
      rows.innerHTML += row;
     });


  }catch(error){
    console.error("transactions load failed:", error);
    const rows=document.getElementById("dataRows");
    if(rows) rows.innerHTML=`<tr><td colspan="8" class="text-danger text-center py-4">${error.message}</td></tr>`;
  }
});

//document.getElementById("transactionfilterForm").addEventListener("submit", async function (event){
//    event.preventDefault();
async function filterTransactions(event) {
  event.preventDefault();
  try{
    const params = new URLSearchParams();

    from_date = document.getElementById("fromDate").value;
    to_date = document.getElementById("toDate").value;
    types = document.getElementById("typeFilter").value;

    if (from_date) params.append("from_date", from_date);
    if (to_date) params.append("to_date", to_date);
    if (types) params.append("types", types);

    const query_params = params.toString()

    console.log("filter", query_params);

    const rows = document.getElementById("dataRows");

    rows.innerHTML = "";  // very imp : it removes all rows of showing transactions, before appedning filtered transactions


    // instead of params, create const dict = {all fields}, give in options = dict for apiRequest
    const response = await apiRequest(`${API.transactions}?${query_params}`);
    if(response.length===0) rows.innerHTML='<tr><td colspan="8" class="empty-state">No records found.</td></tr>';
    response.forEach(d =>{
      const row = `
      <tr>
       <td>${d.transaction_date}</td>
       <td>${d.description}</td>
       <td>${d.transaction_type}</td>
       <td>${d.account_type}</td>
       <td>${d.category_name}</td>
       <td>${d.amount_paise}</td>
      </tr>
      `
      rows.innerHTML += row;
    })
  }
  catch (error){
    console.error(error);
    alert("Filter failed");
  }
}

document.getElementById("transactionfilterForm").addEventListener("submit", filterTransactions);

async function loadAccounts() {

  const accounts = await apiRequest(API.accounts);

  const dropdown = document.getElementById("account_id");

  accounts.forEach(account =>{
    const option = document.createElement("option");
    option.value = account.account_id;
    option.textContent = account.account_type;

    dropdown.appendChild(option);
  });
  
}

async function loadCategories() {
  const categories = await apiRequest(API.categories);
  console.log("categories loaded", categories);
  const dropdown = document.getElementById("categories_id");

  categories.forEach(category => {
    const option = document.createElement("option");
    console.log("categories loaded", category.category_name);
    option.value = category.categories_id;
    option.textContent = category.category_name;

    dropdown.appendChild(option);
  });
  
}

async function initPage() {
  await loadAccounts();
  await loadCategories();
}
document.addEventListener("DOMContentLoaded", initPage);
