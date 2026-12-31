// Update these URLs to match YOUR FastAPI routes.
// Keep the API prefix consistent with your backend.
const API_BASE_URL = "http://127.0.0.1:8000";

const API = {
  login: "/login",
  register: "/user",
  accounts: "/account",
  categories: "/categories",
  paymentMethods: "/payment_method",
  transactions: "/transaction",
  budgets: "/budget",
  recurring: "/recurring_transaction",
  balances: "/balance",
  summary: "/allsummary",
  report:"/report"
};

// Change tokenKey if your backend/client uses a different convention.
const TOKEN_KEY = "my_os_access_token";
