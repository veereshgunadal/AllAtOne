// API endpoint and response field names may need adjustment to match your backend.
document.addEventListener("DOMContentLoaded", async ()=>{
  if(!getToken()){ location.href = "/login"; return; }
  try{
    // Starter connection: inspect your API response in the browser console.
    // Add rendering logic after confirming the exact response schema.
    const data = await apiRequest(API.budgets);
    console.log("budgets API response:", data);
    const rows = document.getElementById("dataRows");

    data.forEach(d => {
      const row = `
      <tr>
       <td>${d.period_type}</td>
       <td>${d.categories_id}</td>
       <td>${d.budget_amount_paise}</td>
       <td>${d.start_date}</td>
       <td>${d.end_date}</td>
      </tr>
      `;
      rows.innerHTML += row;
    });
      
  }catch(error){
    console.error("budgets load failed:", error);
    const rows=document.getElementById("dataRows");
    if(rows) rows.innerHTML=`<tr><td colspan="8" class="text-danger text-center py-4">${error.message}</td></tr>`;
  }
});

document.getElementById("budgetForm").addEventListener("submit", async function (event) {
  event.preventDefault();
  const requestData = {
    user_id : document.getElementById("user_id").value,
    categories_id : document.getElementById("categories_id").value,
    budget_amount_paise : Number(document.getElementById("budget_amount_paise").value),
    period_type : document.getElementById("periodtype").value,
    start_date : document.getElementById("start_date").value,
    end_date : document.getElementById("end_date").value
  }
  console.log("budget req data", requestData);
  try{
    const options = {
      method : "POST",
      body : JSON.stringify(requestData)
    }
  
    const response = await apiRequest(API.budgets, options);
    console.log("Payment Method creation response success");
    console.log("Payment Method creation response  ", response)
    alert("creation success");
  }
  catch (error){
    console.error("categories creation failed:", error);
    alert("creation fail");
  }
  
})

async function loadCategories() {
  console.log("loading category");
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
    alert("fail")
  }
};

async function initPage() {
  console.log("init page");
  loadCategories()
};

document.addEventListener("DOMContentLoaded", initPage);
