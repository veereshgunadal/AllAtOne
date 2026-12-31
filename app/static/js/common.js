function getToken(){ return sessionStorage.getItem(TOKEN_KEY); }
function authHeaders(json=true){
  const headers = {};
  if(json) headers["Content-Type"] = "application/json";
  const token = getToken();
  if(token) headers["Authorization"] = `Bearer ${token}`;
  console.log(headers);
  return headers;
}
async function apiRequest(path, options={}){
  const response = await fetch(`${API_BASE_URL}${path}`, {
    ...options,
    headers: {...authHeaders(options.body !== undefined), ...(options.headers || {})}
  });
  if(response.status === 204) return null;
  const raw = await response.text();
  let data = null;
  try { data = raw ? JSON.parse(raw) : null; } catch { data = raw; }
  if(!response.ok){
    const message = data?.detail || data?.message || `Request failed (${response.status})`;
    throw new Error(typeof message === "string" ? message : JSON.stringify(message));
  }
  return data;
}
function money(paise){ return new Intl.NumberFormat("en-IN",{style:"currency",currency:"INR"}).format((Number(paise)||0)/100); }
// If your API returns rupees rather than integer paise, replace money() with:
// function money(rupees){ return new Intl.NumberFormat("en-IN",{style:"currency",currency:"INR"}).format(Number(rupees)||0); }
function showError(elementId, error){ const el=document.getElementById(elementId); if(el) el.textContent=error.message || String(error); }
document.addEventListener("DOMContentLoaded",()=>{
  const toggle=document.getElementById("menuToggle");
  if(toggle) toggle.addEventListener("click",()=>document.querySelector(".sidebar")?.classList.toggle("open"));
  const logout=document.getElementById("logoutButton");
  if(logout) logout.addEventListener("click",()=>{sessionStorage.removeItem(TOKEN_KEY);location.href="../index.html";});
});
