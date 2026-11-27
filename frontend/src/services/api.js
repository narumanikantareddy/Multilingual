// const API_BASE_URL = "http://127.0.0.1:8000";

// export async function getAdmissionEvents() {
//   const response = await fetch(
//     `${API_BASE_URL}/admission-events`
//   );

//   if (!response.ok) {
//     throw new Error("Failed to load admission events.");
//   }

//   return response.json();
// }

// export async function getRecommendations(form) {
//   const response = await fetch(
//     `${API_BASE_URL}/api/v1/recommendations`,
//     {
//       method: "POST",
//       headers: {
//         "Content-Type": "application/json",
//       },
//       body: JSON.stringify({
//         ...form,
//         percentage: Number(form.percentage),
//         maximum_budget: Number(form.maximum_budget),
//       }),
//     }
//   );

//   if (!response.ok) {
//     const errorData = await response.json().catch(() => null);

//     throw new Error(
//       errorData?.detail || "Failed to get recommendations."
//     );
//   }

//   return response.json();
// }



const API_BASE_URL = "http://127.0.0.1:8000";

// Shared helper for handling API responses.
async function requestJson(url, options = {}) {
  const response = await fetch(url, {
    ...options,
    headers: {
      Accept: "application/json",
      ...options.headers,
    },
  });

  const text = await response.text();
  let data = null;

  try {
    data = text ? JSON.parse(text) : null;
  } catch {
    throw new Error("Backend returned an invalid JSON response.");
  }

  if (!response.ok) {
    throw new Error(
      data?.detail ||
        data?.message ||
        `Server returned HTTP ${response.status}`
    );
  }

  return data;
}

// Get admission events.
export async function getAdmissionEvents() {
  return requestJson(`${API_BASE_URL}/admission-events`);
}

// Get college and program recommendations.
export async function getRecommendations(form) {
  return requestJson(
    `${API_BASE_URL}/api/v1/recommendations`,
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        ...form,
        percentage: Number(form.percentage),
        maximum_budget: Number(form.maximum_budget),
      }),
    }
  );
}

// Generate the personalized admission roadmap.
export async function createRoadmap(form, studentId) {
  if (!Number.isInteger(Number(studentId)) || Number(studentId) < 1) {
    throw new Error("A valid student ID is required to create the roadmap.");
  }

  return requestJson(`${API_BASE_URL}/api/v1/roadmap`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      student_id: Number(studentId),
      qualification: form.qualification,
      percentage: Number(form.percentage),
      subjects: form.subjects,
      entrance_exam: form.entrance_exam || null,
      category: form.category || "General",
      preferred_branches: form.preferred_branches || null,
      preferred_states: form.preferred_states || null,
      preferred_cities: form.preferred_cities || null,
      maximum_budget:
        form.maximum_budget === "" ||
        form.maximum_budget == null
          ? null
          : Number(form.maximum_budget),
      hostel_required: Boolean(form.hostel_required),
      government_college_preferred: Boolean(
        form.government_college_preferred
      ),
    }),
  });
}

// Send a message to the admission chatbot.
export async function sendChatMessage(message) {
  if (!message.trim()) {
    throw new Error("Please enter a message.");
  }

  return requestJson(`${API_BASE_URL}/api/v1/chat`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ message }),
  });
}

// Update a saved document's completion status.
export async function updateDocumentStatus(documentId, status) {
  if (!Number.isInteger(Number(documentId)) || Number(documentId) < 1) {
    throw new Error("A valid document ID is required.");
  }

  if (!["Pending", "Completed"].includes(status)) {
    throw new Error("Document status must be Pending or Completed.");
  }

  return requestJson(
    `${API_BASE_URL}/api/v1/documents/${Number(documentId)}`,
    {
      method: "PATCH",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ status }),
    }
  );
}

