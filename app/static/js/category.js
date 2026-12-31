// API endpoint and response field names may need adjustment to match your backend.
document.addEventListener("DOMContentLoaded", async ()=>{
    if(!getToken()){ location.href = "/login"; return; }
    try{
      // Starter connection: inspect your API response in the browser console.
      // Add rendering logic after confirming the exact response schema.
      const data = await apiRequest(API.categories);
      console.log("categories API response:", data);
      const rows = document.getElementById("dataRows");
      
      
      data.forEach(d => {
        const row = `
        <tr>
         <td>${d.category_name}</td>
         <td>${d.category_type}</td>
         <td>${d.parent_category_id}</td>
         <td>${d.is_active}</td>
        </tr>
        `;
        rows.innerHTML += row;
      });
  
    }catch(error){
      console.error("categories load failed:", error);
      const rows=document.getElementById("dataRows");
      if(rows) rows.innerHTML=`<tr><td colspan="8" class="text-danger text-center py-4">${error.message}</td></tr>`;
    }
  });
  
console.log("page came");

document.getElementById("categoryForm").addEventListener("submit", async function (event) {
    event.preventDefault();
    console.log("i m inside");
    
    const requestData ={
      user_id : document.getElementById("user_id").value,
      category_name :document.getElementById("categoryName").value,
      category_type : document.getElementById("categoryType").value,
      parent_category_id : Number(document.getElementById("parentcategoryId").value)
    }
  
    try{
      const options = {
        method : "POST",
        body : JSON.stringify(requestData)
      }
      
      console.log(options);
      const response = await apiRequest(API.categories, options);
      console.log("category creation response success");
      console.log("categories creation response  ", response)
      alert("creation success");
    }
    catch (error){
      console.error("categories creation failed:", error);
      alert("creation fail");
    }
});  
  