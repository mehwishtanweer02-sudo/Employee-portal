// Synthetic browser UI behavior for Employee Portal.
const API_BASE_URL = "/api";

export async function loadEmployee(employeeId) {
  return fetch(`${API_BASE_URL}/employees/${employeeId}`);
}

export async function submitLeaveRequest(payload) {
  return fetch(`${API_BASE_URL}/leave-requests`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}
