





// import { useEffect, useState } from "react";
// import "./App.css";

// const API_BASE_URL = "http://127.0.0.1:8000";

// function App() {
//   const [language, setLanguage] = useState("English");

//   const [form, setForm] = useState({
//     qualification: "12th",
//     percentage: 75,
//     subjects: "Mathematics,Physics",
//     entrance_exam: "JEE Main",
//     category: "General",
//     preferred_branches: "CSE",
//     preferred_states: "Andhra Pradesh",
//     preferred_cities: "Test City",
//     maximum_budget: 100000,
//     hostel_required: true,
//     government_college_preferred: false,
//   });

//   const [recommendations, setRecommendations] = useState([]);
//   const [admissionEvents, setAdmissionEvents] = useState([]);

//   const [loading, setLoading] = useState(false);
//   const [eventsLoading, setEventsLoading] = useState(true);

//   const [error, setError] = useState("");
//   const [eventsError, setEventsError] = useState("");

//   // ============================================================
//   // TRANSLATIONS
//   // ============================================================

//   const translations = {
//     English: {
//       brand: "AI-POWERED EDUCATION ASSISTANT",
//       title: "Multilingual Admission Navigator",
//       subtitle:
//         "Find eligible technical education programs, scholarships and admission opportunities.",
//       language: "Language",

//       badge: "STUDENT ADMISSION ASSISTANT",

//       introTitle: "Let's find the right admission options for you.",
//       introText:
//         "Enter your academic details and preferences. The system will check eligibility and rank suitable colleges and programs.",

//       studentInfo: "Student Information",
//       studentInfoText:
//         "Provide your academic details and admission preferences.",

//       qualification: "Qualification",
//       percentage: "Percentage",
//       subjects: "Subjects",
//       entranceExam: "Entrance Exam",
//       category: "Category",
//       branch: "Preferred Branch",
//       state: "Preferred State",
//       city: "Preferred City",
//       budget: "Maximum Budget",

//       hostel: "Hostel required",
//       government: "Prefer government college",

//       findOptions: "Find My Options",
//       finding: "Finding Recommendations...",

//       recommendations: "Recommended Programs",
//       suitable: "suitable admission option",
//       found: "found.",

//       whyMatch: "Why this matches:",
//       annualFee: "Annual Fee",

//       eligibility: "Eligibility",

//       scholarships: "Scholarships available",
//       noScholarships: "No matching scholarships found.",
//       deadline: "Deadline",
//       scholarshipWebsite: "Scholarship Website",

//       events: "Upcoming Admission Events",
//       eventsText:
//         "Important application deadlines, opening dates and counselling schedules.",

//       start: "Start",
//       end: "End",
//       source: "Source",

//       loadingEvents: "Loading admission events...",
//       noEvents: "No admission events are currently available.",

//       applicationStart: "Application Start",
//       applicationDeadline: "Application Deadline",
//       counselling: "Counselling",

//       footer:
//         "Multilingual Admission Navigator • Technical Education Assistance",
//     },

//     Telugu: {
//       brand: "AI ఆధారిత విద్యా సహాయకుడు",
//       title: "బహుభాషా ప్రవేశ మార్గదర్శి",
//       subtitle:
//         "సాంకేతిక విద్యా కోర్సులు, స్కాలర్‌షిప్‌లు మరియు ప్రవేశ అవకాశాలను కనుగొనండి.",
//       language: "భాష",

//       badge: "విద్యార్థి ప్రవేశ సహాయకుడు",

//       introTitle: "మీకు సరైన ప్రవేశ అవకాశాలను కనుగొందాం.",
//       introText:
//         "మీ విద్యా వివరాలు మరియు అభిరుచులను నమోదు చేయండి. సిస్టమ్ అర్హతను పరిశీలించి సరైన కళాశాలలు మరియు కోర్సులను సూచిస్తుంది.",

//       studentInfo: "విద్యార్థి సమాచారం",
//       studentInfoText:
//         "మీ విద్యా వివరాలు మరియు ప్రవేశ అభిరుచులను నమోదు చేయండి.",

//       qualification: "విద్యార్హత",
//       percentage: "శాతం",
//       subjects: "విషయాలు",
//       entranceExam: "ప్రవేశ పరీక్ష",
//       category: "వర్గం",
//       branch: "ఇష్టమైన శాఖ",
//       state: "ఇష్టమైన రాష్ట్రం",
//       city: "ఇష్టమైన నగరం",
//       budget: "గరిష్ట బడ్జెట్",

//       hostel: "హాస్టల్ అవసరం",
//       government: "ప్రభుత్వ కళాశాలకు ప్రాధాన్యత",

//       findOptions: "నా ఎంపికలను కనుగొనండి",
//       finding: "సిఫార్సులను కనుగొంటోంది...",

//       recommendations: "సిఫార్సు చేసిన కోర్సులు",
//       suitable: "సరైన ప్రవేశ ఎంపికలు",
//       found: "కనుగొనబడ్డాయి.",

//       whyMatch: "ఇది ఎందుకు సరిపోతుంది:",
//       annualFee: "వార్షిక ఫీజు",

//       eligibility: "అర్హత",

//       scholarships: "అందుబాటులో ఉన్న స్కాలర్‌షిప్‌లు",
//       noScholarships: "సరిపోలే స్కాలర్‌షిప్‌లు కనుగొనబడలేదు.",
//       deadline: "చివరి తేదీ",
//       scholarshipWebsite: "స్కాలర్‌షిప్ వెబ్‌సైట్",

//       events: "రాబోయే ప్రవేశ కార్యక్రమాలు",
//       eventsText:
//         "దరఖాస్తు ప్రారంభ తేదీలు, చివరి తేదీలు మరియు కౌన్సెలింగ్ షెడ్యూల్.",

//       start: "ప్రారంభం",
//       end: "ముగింపు",
//       source: "మూలం",

//       loadingEvents: "ప్రవేశ కార్యక్రమాలను లోడ్ చేస్తోంది...",
//       noEvents: "ప్రస్తుతం ప్రవేశ కార్యక్రమాలు అందుబాటులో లేవు.",

//       applicationStart: "దరఖాస్తు ప్రారంభం",
//       applicationDeadline: "దరఖాస్తు చివరి తేదీ",
//       counselling: "కౌన్సెలింగ్",

//       footer: "బహుభాషా ప్రవేశ మార్గదర్శి • సాంకేతిక విద్యా సహాయం",
//     },

//     Hindi: {
//       brand: "AI-संचालित शिक्षा सहायक",
//       title: "बहुभाषी प्रवेश मार्गदर्शक",
//       subtitle:
//         "तकनीकी शिक्षा के योग्य कार्यक्रम, छात्रवृत्तियां और प्रवेश अवसर खोजें।",
//       language: "भाषा",

//       badge: "छात्र प्रवेश सहायक",

//       introTitle: "आइए आपके लिए सही प्रवेश विकल्प खोजें।",
//       introText:
//         "अपनी शैक्षणिक जानकारी और प्राथमिकताएं दर्ज करें। सिस्टम पात्रता की जांच करेगा और उपयुक्त कॉलेज तथा कार्यक्रम सुझाएगा।",

//       studentInfo: "छात्र जानकारी",
//       studentInfoText:
//         "अपनी शैक्षणिक जानकारी और प्रवेश प्राथमिकताएं दर्ज करें।",

//       qualification: "योग्यता",
//       percentage: "प्रतिशत",
//       subjects: "विषय",
//       entranceExam: "प्रवेश परीक्षा",
//       category: "श्रेणी",
//       branch: "पसंदीदा शाखा",
//       state: "पसंदीदा राज्य",
//       city: "पसंदीदा शहर",
//       budget: "अधिकतम बजट",

//       hostel: "हॉस्टल आवश्यक है",
//       government: "सरकारी कॉलेज को प्राथमिकता",

//       findOptions: "मेरे विकल्प खोजें",
//       finding: "सिफारिशें खोजी जा रही हैं...",

//       recommendations: "अनुशंसित कार्यक्रम",
//       suitable: "उपयुक्त प्रवेश विकल्प",
//       found: "मिले।",

//       whyMatch: "यह क्यों उपयुक्त है:",
//       annualFee: "वार्षिक शुल्क",

//       eligibility: "पात्रता",

//       scholarships: "उपलब्ध छात्रवृत्तियां",
//       noScholarships: "कोई उपयुक्त छात्रवृत्ति नहीं मिली।",
//       deadline: "अंतिम तिथि",
//       scholarshipWebsite: "छात्रवृत्ति वेबसाइट",

//       events: "आगामी प्रवेश कार्यक्रम",
//       eventsText:
//         "महत्वपूर्ण आवेदन तिथियां, अंतिम तिथियां और काउंसलिंग कार्यक्रम।",

//       start: "आरंभ",
//       end: "समाप्ति",
//       source: "स्रोत",

//       loadingEvents: "प्रवेश कार्यक्रम लोड हो रहे हैं...",
//       noEvents: "वर्तमान में कोई प्रवेश कार्यक्रम उपलब्ध नहीं है।",

//       applicationStart: "आवेदन प्रारंभ",
//       applicationDeadline: "आवेदन की अंतिम तिथि",
//       counselling: "काउंसलिंग",

//       footer: "बहुभाषी प्रवेश मार्गदर्शक • तकनीकी शिक्षा सहायता",
//     },
//   };

//   const t = translations[language];

//   // ============================================================
//   // FORM HANDLING
//   // ============================================================

//   const handleChange = (event) => {
//     const { name, value, type, checked } = event.target;

//     setForm((previous) => ({
//       ...previous,
//       [name]: type === "checkbox" ? checked : value,
//     }));
//   };

//   // ============================================================
//   // RECOMMENDATIONS
//   // ============================================================

//   const findRecommendations = async (event) => {
//     event.preventDefault();

//     setLoading(true);
//     setError("");
//     setRecommendations([]);

//     try {
//       const response = await fetch(
//         `${API_BASE_URL}/api/v1/recommendations`,
//         {
//           method: "POST",
//           headers: {
//             "Content-Type": "application/json",
//             Accept: "application/json",
//           },
//           body: JSON.stringify({
//             ...form,
//             percentage: Number(form.percentage),
//             maximum_budget: Number(form.maximum_budget),
//           }),
//         }
//       );

//       const text = await response.text();

//       let data = null;

//       try {
//         data = text ? JSON.parse(text) : null;
//       } catch {
//         throw new Error(
//           "Backend returned an invalid JSON response."
//         );
//       }

//       if (!response.ok) {
//         const backendMessage =
//           data?.detail ||
//           data?.message ||
//           `Server returned HTTP ${response.status}`;

//         throw new Error(backendMessage);
//       }

//       console.log("Recommendations response:", data);

//       setRecommendations(data?.recommendations || []);
//     } catch (err) {
//       console.error("Recommendation error:", err);

//       setError(
//         `Unable to get recommendations: ${
//           err?.message || "Unknown error"
//         }`
//       );
//     } finally {
//       setLoading(false);
//     }
//   };

//   // ============================================================
//   // ADMISSION EVENTS
//   // ============================================================

//   useEffect(() => {
//     async function loadAdmissionEvents() {
//       try {
//         setEventsLoading(true);
//         setEventsError("");

//         const response = await fetch(
//           `${API_BASE_URL}/admission-events`,
//           {
//             method: "GET",
//             headers: {
//               Accept: "application/json",
//             },
//           }
//         );

//         // Read response first so we can see exactly
//         // what the backend returned.
//         const text = await response.text();

//         let data = null;

//         try {
//           data = text ? JSON.parse(text) : null;
//         } catch {
//           throw new Error(
//             `Backend returned invalid JSON. Response: ${text}`
//           );
//         }

//         console.log("Admission events response:", data);

//         if (!response.ok) {
//           const backendMessage =
//             data?.detail ||
//             data?.message ||
//             `Server returned HTTP ${response.status}`;

//           throw new Error(backendMessage);
//         }

//         /*
//           Support multiple possible backend response formats.

//           Format 1:
//           [
//             {...},
//             {...}
//           ]

//           Format 2:
//           {
//             "events": [
//               {...},
//               {...}
//             ]
//           }

//           Format 3:
//           {
//             "admission_events": [
//               {...},
//               {...}
//             ]
//           }
//         */

//         let events = [];

//         if (Array.isArray(data)) {
//           events = data;
//         } else if (Array.isArray(data?.events)) {
//           events = data.events;
//         } else if (Array.isArray(data?.admission_events)) {
//           events = data.admission_events;
//         }

//         console.log("Processed admission events:", events);

//         setAdmissionEvents(events);
//       } catch (err) {
//         console.error("Admission events error:", err);

//         setAdmissionEvents([]);

//         setEventsError(
//           `Unable to load admission events: ${
//             err?.message || "Unknown error"
//           }`
//         );
//       } finally {
//         setEventsLoading(false);
//       }
//     }

//     loadAdmissionEvents();
//   }, []);

//   // ============================================================
//   // DATE FORMAT
//   // ============================================================

//   const formatDate = (date) => {
//     if (!date) {
//       return "N/A";
//     }

//     const parsedDate = new Date(date);

//     if (Number.isNaN(parsedDate.getTime())) {
//       return "N/A";
//     }

//     const locale =
//       language === "English"
//         ? "en-IN"
//         : language === "Telugu"
//         ? "te-IN"
//         : "hi-IN";

//     return parsedDate.toLocaleDateString(locale, {
//       day: "2-digit",
//       month: "short",
//       year: "numeric",
//     });
//   };

//   // ============================================================
//   // EVENT TYPE
//   // ============================================================

//   const getEventClass = (eventType) => {
//     if (eventType === "Application Start") {
//       return "event-start";
//     }

//     if (eventType === "Application Deadline") {
//       return "event-deadline";
//     }

//     if (eventType === "Counselling") {
//       return "event-counselling";
//     }

//     return "event-default";
//   };

//   const getEventType = (eventType) => {
//     if (eventType === "Application Start") {
//       return t.applicationStart;
//     }

//     if (eventType === "Application Deadline") {
//       return t.applicationDeadline;
//     }

//     if (eventType === "Counselling") {
//       return t.counselling;
//     }

//     return eventType;
//   };

//   // ============================================================
//   // UI
//   // ============================================================

//   return (
//     <div className="app">
//       {/* ======================================================
//           HEADER
//       ======================================================= */}

//       <header className="header">
//         <div>
//           <p className="brand-small">{t.brand}</p>

//           <h1>{t.title}</h1>

//           <p className="subtitle">{t.subtitle}</p>
//         </div>

//         <div className="language-box">
//           <label htmlFor="language">{t.language}</label>

//           <select
//             id="language"
//             value={language}
//             onChange={(event) =>
//               setLanguage(event.target.value)
//             }
//           >
//             <option value="English">English</option>
//             <option value="Telugu">Telugu</option>
//             <option value="Hindi">Hindi</option>
//           </select>
//         </div>
//       </header>

//       {/* ======================================================
//           MAIN
//       ======================================================= */}

//       <main className="main-content">
//         {/* ====================================================
//             INTRO
//         ===================================================== */}

//         <section className="intro-card">
//           <span className="badge">{t.badge}</span>

//           <h2>{t.introTitle}</h2>

//           <p>{t.introText}</p>
//         </section>

//         {/* ====================================================
//             STUDENT FORM
//         ===================================================== */}

//         <section className="form-card">
//           <div className="section-heading">
//             <h2>{t.studentInfo}</h2>

//             <p>{t.studentInfoText}</p>
//           </div>

//           <form onSubmit={findRecommendations}>
//             <div className="form-grid">
//               {/* Qualification */}

//               <div className="field">
//                 <label htmlFor="qualification">
//                   {t.qualification}
//                 </label>

//                 <input
//                   id="qualification"
//                   name="qualification"
//                   value={form.qualification}
//                   onChange={handleChange}
//                 />
//               </div>

//               {/* Percentage */}

//               <div className="field">
//                 <label htmlFor="percentage">
//                   {t.percentage}
//                 </label>

//                 <input
//                   id="percentage"
//                   name="percentage"
//                   type="number"
//                   min="0"
//                   max="100"
//                   value={form.percentage}
//                   onChange={handleChange}
//                 />
//               </div>

//               {/* Subjects */}

//               <div className="field">
//                 <label htmlFor="subjects">
//                   {t.subjects}
//                 </label>

//                 <input
//                   id="subjects"
//                   name="subjects"
//                   value={form.subjects}
//                   onChange={handleChange}
//                   placeholder="Mathematics,Physics"
//                 />
//               </div>

//               {/* Entrance Exam */}

//               <div className="field">
//                 <label htmlFor="entrance_exam">
//                   {t.entranceExam}
//                 </label>

//                 <input
//                   id="entrance_exam"
//                   name="entrance_exam"
//                   value={form.entrance_exam}
//                   onChange={handleChange}
//                   placeholder="JEE Main"
//                 />
//               </div>

//               {/* Category */}

//               <div className="field">
//                 <label htmlFor="category">
//                   {t.category}
//                 </label>

//                 <select
//                   id="category"
//                   name="category"
//                   value={form.category}
//                   onChange={handleChange}
//                 >
//                   <option value="General">General</option>
//                   <option value="OBC">OBC</option>
//                   <option value="SC">SC</option>
//                   <option value="ST">ST</option>
//                 </select>
//               </div>

//               {/* Branch */}

//               <div className="field">
//                 <label htmlFor="preferred_branches">
//                   {t.branch}
//                 </label>

//                 <input
//                   id="preferred_branches"
//                   name="preferred_branches"
//                   value={form.preferred_branches}
//                   onChange={handleChange}
//                   placeholder="CSE,ECE"
//                 />
//               </div>

//               {/* State */}

//               <div className="field">
//                 <label htmlFor="preferred_states">
//                   {t.state}
//                 </label>

//                 <input
//                   id="preferred_states"
//                   name="preferred_states"
//                   value={form.preferred_states}
//                   onChange={handleChange}
//                   placeholder="Andhra Pradesh"
//                 />
//               </div>

//               {/* City */}

//               <div className="field">
//                 <label htmlFor="preferred_cities">
//                   {t.city}
//                 </label>

//                 <input
//                   id="preferred_cities"
//                   name="preferred_cities"
//                   value={form.preferred_cities}
//                   onChange={handleChange}
//                   placeholder="Test City"
//                 />
//               </div>

//               {/* Budget */}

//               <div className="field">
//                 <label htmlFor="maximum_budget">
//                   {t.budget}
//                 </label>

//                 <input
//                   id="maximum_budget"
//                   name="maximum_budget"
//                   type="number"
//                   min="0"
//                   value={form.maximum_budget}
//                   onChange={handleChange}
//                 />
//               </div>
//             </div>

//             {/* Checkboxes */}

//             <div className="checkbox-row">
//               <label>
//                 <input
//                   type="checkbox"
//                   name="hostel_required"
//                   checked={form.hostel_required}
//                   onChange={handleChange}
//                 />

//                 {t.hostel}
//               </label>

//               <label>
//                 <input
//                   type="checkbox"
//                   name="government_college_preferred"
//                   checked={
//                     form.government_college_preferred
//                   }
//                   onChange={handleChange}
//                 />

//                 {t.government}
//               </label>
//             </div>

//             {/* Submit */}

//             <button
//               className="primary-button"
//               type="submit"
//               disabled={loading}
//             >
//               {loading ? t.finding : t.findOptions}
//             </button>
//           </form>
//         </section>

//         {/* ====================================================
//             RECOMMENDATION ERROR
//         ===================================================== */}

//         {error && (
//           <div className="error-box">
//             {error}
//           </div>
//         )}

//         {/* ====================================================
//             RECOMMENDATIONS
//         ===================================================== */}

//         {recommendations.length > 0 && (
//           <section className="results-section">
//             <div className="section-heading">
//               <h2>{t.recommendations}</h2>

//               <p>
//                 {recommendations.length} {t.suitable}
//                 {language === "English" &&
//                 recommendations.length !== 1
//                   ? "s"
//                   : ""}{" "}
//                 {t.found}
//               </p>
//             </div>

//             <div className="results-grid">
//               {recommendations.map((item, index) => (
//                 <article
//                   className="recommendation-card"
//                   key={`${item.college_id}-${item.program_id}-${index}`}
//                 >
//                   {/* Match Score */}

//                   <div className="score">
//                     {item.match_score}
//                     <span>/100</span>
//                   </div>

//                   <div className="card-content">
//                     {/* Degree */}

//                     <p className="card-label">
//                       {item.degree}
//                     </p>

//                     {/* Program */}

//                     <h3>{item.program_name}</h3>

//                     {/* College */}

//                     <p className="college-name">
//                       {item.college_name}
//                     </p>

//                     {/* Details */}

//                     <div className="details">
//                       <span>{item.branch}</span>

//                       <span>{item.city}</span>

//                       <span>{item.state}</span>
//                     </div>

//                     {/* Fee */}

//                     <p className="fee">
//                       {t.annualFee}: ₹
//                       {Number(
//                         item.fee || 0
//                       ).toLocaleString("en-IN")}
//                     </p>

//                     {/* Reasons */}

//                     {item.reasons?.length > 0 && (
//                       <div className="reasons">
//                         <strong>{t.whyMatch}</strong>

//                         <ul>
//                           {item.reasons.map(
//                             (reason, reasonIndex) => (
//                               <li key={reasonIndex}>
//                                 {reason}
//                               </li>
//                             )
//                           )}
//                         </ul>
//                       </div>
//                     )}

//                     {/* Eligibility */}

//                     {item.eligibility && (
//                       <div className="eligibility">
//                         <strong>
//                           {t.eligibility}:{" "}
//                           {item.eligibility.status}
//                         </strong>

//                         {item.eligibility.explanation
//                           ?.length > 0 && (
//                           <ul>
//                             {item.eligibility.explanation.map(
//                               (
//                                 explanation,
//                                 explanationIndex
//                               ) => (
//                                 <li
//                                   key={
//                                     explanationIndex
//                                   }
//                                 >
//                                   {explanation}
//                                 </li>
//                               )
//                             )}
//                           </ul>
//                         )}
//                       </div>
//                     )}

//                     {/* Scholarships */}

//                     {item.scholarships?.length > 0 ? (
//                       <div className="scholarships">
//                         <strong>
//                           {t.scholarships}
//                         </strong>

//                         {item.scholarships.map(
//                           (
//                             scholarship,
//                             scholarshipIndex
//                           ) => (
//                             <div
//                               className="scholarship"
//                               key={
//                                 scholarship.scholarship_id ||
//                                 scholarshipIndex
//                               }
//                             >
//                               <h4>
//                                 {scholarship.name}
//                               </h4>

//                               <p>
//                                 {scholarship.provider}
//                               </p>

//                               {scholarship.description && (
//                                 <p>
//                                   {
//                                     scholarship.description
//                                   }
//                                 </p>
//                               )}

//                               {scholarship.application_deadline && (
//                                 <small>
//                                   {t.deadline}:{" "}
//                                   {formatDate(
//                                     scholarship.application_deadline
//                                   )}
//                                 </small>
//                               )}

//                               {scholarship.website && (
//                                 <p>
//                                   <a
//                                     href={
//                                       scholarship.website
//                                     }
//                                     target="_blank"
//                                     rel="noreferrer"
//                                   >
//                                     {
//                                       t.scholarshipWebsite
//                                     }
//                                   </a>
//                                 </p>
//                               )}
//                             </div>
//                           )
//                         )}
//                       </div>
//                     ) : (
//                       <div className="no-scholarships">
//                         <small>
//                           {t.noScholarships}
//                         </small>
//                       </div>
//                     )}
//                   </div>
//                 </article>
//               ))}
//             </div>
//           </section>
//         )}

//         {/* ====================================================
//             ADMISSION EVENTS
//         ===================================================== */}

//         <section className="events-section">
//           <div className="section-heading">
//             <h2>{t.events}</h2>

//             <p>{t.eventsText}</p>
//           </div>

//           {/* Loading */}

//           {eventsLoading && (
//             <div className="loading-box">
//               {t.loadingEvents}
//             </div>
//           )}

//           {/* Error */}

//           {eventsError && (
//             <div className="error-box">
//               {eventsError}
//             </div>
//           )}

//           {/* No Events */}

//           {!eventsLoading &&
//             !eventsError &&
//             admissionEvents.length === 0 && (
//               <div className="loading-box">
//                 {t.noEvents}
//               </div>
//             )}

//           {/* Events */}

//           {!eventsLoading &&
//             !eventsError &&
//             admissionEvents.length > 0 && (
//               <div className="events-grid">
//                 {admissionEvents.map(
//                   (event, index) => (
//                     <article
//                       className={`event-card ${getEventClass(
//                         event.event_type
//                       )}`}
//                       key={
//                         event.id ||
//                         `${event.event_type}-${index}`
//                       }
//                     >
//                       {/* Event Header */}

//                       <div className="event-header">
//                         <span className="event-type">
//                           {getEventType(
//                             event.event_type
//                           )}
//                         </span>

//                         <span className="academic-year">
//                           {event.academic_year}
//                         </span>
//                       </div>

//                       {/* Description */}

//                       <h3>
//                         {event.description ||
//                           "Admission Event"}
//                       </h3>

//                       {/* Dates */}

//                       <div className="event-dates">
//                         <div>
//                           <span>{t.start}</span>

//                           <strong>
//                             {formatDate(
//                               event.start_date
//                             )}
//                           </strong>
//                         </div>

//                         <div>
//                           <span>{t.end}</span>

//                           <strong>
//                             {formatDate(
//                               event.end_date
//                             )}
//                           </strong>
//                         </div>
//                       </div>

//                       {/* Source */}

//                       {event.source_document && (
//                         <small className="event-source">
//                           {t.source}:{" "}
//                           {event.source_document}
//                         </small>
//                       )}
//                     </article>
//                   )
//                 )}
//               </div>
//             )}
//         </section>
//       </main>

//       {/* ======================================================
//           FOOTER
//       ======================================================= */}

//       <footer>
//         <p>{t.footer}</p>
//       </footer>
//     </div>
//   );
// }

// export default App;













import { useEffect, useState } from "react";
import {
  createRoadmap,
  sendChatMessage,
  updateDocumentStatus,
} from "./services/api";
import "./App.css";

const API_BASE_URL = "http://127.0.0.1:8000";

function App() {
  const [language, setLanguage] = useState("English");

  const [form, setForm] = useState({
    qualification: "12th",
    percentage: 75,
    subjects: "Mathematics,Physics",
    entrance_exam: "JEE Main",
    category: "General",
    preferred_branches: "CSE",
    preferred_states: "Andhra Pradesh",
    preferred_cities: "Test City",
    maximum_budget: 100000,
    hostel_required: true,
    government_college_preferred: false,
  });

  const [recommendations, setRecommendations] = useState([]);
  const [admissionEvents, setAdmissionEvents] = useState([]);

  // Admission roadmap and readiness
  const [roadmap, setRoadmap] = useState(null);
  const [roadmapLoading, setRoadmapLoading] = useState(false);
  const [roadmapError, setRoadmapError] = useState("");

  // Document checklist
  const [documents, setDocuments] = useState([]);
  const [documentLoadingId, setDocumentLoadingId] = useState(null);
  const [documentError, setDocumentError] = useState("");

  // Chat assistant
  const [chatMessage, setChatMessage] = useState("");
  const [chatMessages, setChatMessages] = useState([]);
  const [chatLoading, setChatLoading] = useState(false);
  const [chatError, setChatError] = useState("");

  const [loading, setLoading] = useState(false);
  const [eventsLoading, setEventsLoading] = useState(true);

  const [error, setError] = useState("");
  const [eventsError, setEventsError] = useState("");

  // ============================================================
  // TRANSLATIONS
  // ============================================================

  const translations = {
    English: {
      brand: "AI-POWERED EDUCATION ASSISTANT",
      title: "Multilingual Admission Navigator",
      subtitle:
        "Find eligible technical education programs, scholarships and admission opportunities.",
      language: "Language",

      badge: "STUDENT ADMISSION ASSISTANT",

      introTitle: "Let's find the right admission options for you.",
      introText:
        "Enter your academic details and preferences. The system will check eligibility and rank suitable colleges and programs.",

      studentInfo: "Student Information",
      studentInfoText:
        "Provide your academic details and admission preferences.",

      qualification: "Qualification",
      percentage: "Percentage",
      subjects: "Subjects",
      entranceExam: "Entrance Exam",
      category: "Category",
      branch: "Preferred Branch",
      state: "Preferred State",
      city: "Preferred City",
      budget: "Maximum Budget",

      hostel: "Hostel required",
      government: "Prefer government college",

      findOptions: "Find My Options",
      finding: "Finding Recommendations...",

      recommendations: "Recommended Programs",
      suitable: "suitable admission option",
      found: "found.",

      whyMatch: "Why this matches:",
      annualFee: "Annual Fee",

      eligibility: "Eligibility",

      scholarships: "Scholarships available",
      noScholarships: "No matching scholarships found.",
      deadline: "Deadline",
      scholarshipWebsite: "Scholarship Website",

      events: "Upcoming Admission Events",
      eventsText:
        "Important application deadlines, opening dates and counselling schedules.",

      start: "Start",
      end: "End",
      source: "Source",

      loadingEvents: "Loading admission events...",
      noEvents: "No admission events are currently available.",

      applicationStart: "Application Start",
      applicationDeadline: "Application Deadline",
      counselling: "Counselling",

      footer:
        "Multilingual Admission Navigator • Technical Education Assistance",
    },

    Telugu: {
      brand: "AI ఆధారిత విద్యా సహాయకుడు",
      title: "బహుభాషా ప్రవేశ మార్గదర్శి",
      subtitle:
        "సాంకేతిక విద్యా కోర్సులు, స్కాలర్‌షిప్‌లు మరియు ప్రవేశ అవకాశాలను కనుగొనండి.",
      language: "భాష",

      badge: "విద్యార్థి ప్రవేశ సహాయకుడు",

      introTitle: "మీకు సరైన ప్రవేశ అవకాశాలను కనుగొందాం.",
      introText:
        "మీ విద్యా వివరాలు మరియు అభిరుచులను నమోదు చేయండి. సిస్టమ్ అర్హతను పరిశీలించి సరైన కళాశాలలు మరియు కోర్సులను సూచిస్తుంది.",

      studentInfo: "విద్యార్థి సమాచారం",
      studentInfoText:
        "మీ విద్యా వివరాలు మరియు ప్రవేశ అభిరుచులను నమోదు చేయండి.",

      qualification: "విద్యార్హత",
      percentage: "శాతం",
      subjects: "విషయాలు",
      entranceExam: "ప్రవేశ పరీక్ష",
      category: "వర్గం",
      branch: "ఇష్టమైన శాఖ",
      state: "ఇష్టమైన రాష్ట్రం",
      city: "ఇష్టమైన నగరం",
      budget: "గరిష్ట బడ్జెట్",

      hostel: "హాస్టల్ అవసరం",
      government: "ప్రభుత్వ కళాశాలకు ప్రాధాన్యత",

      findOptions: "నా ఎంపికలను కనుగొనండి",
      finding: "సిఫార్సులను కనుగొంటోంది...",

      recommendations: "సిఫార్సు చేసిన కోర్సులు",
      suitable: "సరైన ప్రవేశ ఎంపికలు",
      found: "కనుగొనబడ్డాయి.",

      whyMatch: "ఇది ఎందుకు సరిపోతుంది:",
      annualFee: "వార్షిక ఫీజు",

      eligibility: "అర్హత",

      scholarships: "అందుబాటులో ఉన్న స్కాలర్‌షిప్‌లు",
      noScholarships: "సరిపోలే స్కాలర్‌షిప్‌లు కనుగొనబడలేదు.",
      deadline: "చివరి తేదీ",
      scholarshipWebsite: "స్కాలర్‌షిప్ వెబ్‌సైట్",

      events: "రాబోయే ప్రవేశ కార్యక్రమాలు",
      eventsText:
        "దరఖాస్తు ప్రారంభ తేదీలు, చివరి తేదీలు మరియు కౌన్సెలింగ్ షెడ్యూల్.",

      start: "ప్రారంభం",
      end: "ముగింపు",
      source: "మూలం",

      loadingEvents: "ప్రవేశ కార్యక్రమాలను లోడ్ చేస్తోంది...",
      noEvents: "ప్రస్తుతం ప్రవేశ కార్యక్రమాలు అందుబాటులో లేవు.",

      applicationStart: "దరఖాస్తు ప్రారంభం",
      applicationDeadline: "దరఖాస్తు చివరి తేదీ",
      counselling: "కౌన్సెలింగ్",

      footer: "బహుభాషా ప్రవేశ మార్గదర్శి • సాంకేతిక విద్యా సహాయం",
    },

    Hindi: {
      brand: "AI-संचालित शिक्षा सहायक",
      title: "बहुभाषी प्रवेश मार्गदर्शक",
      subtitle:
        "तकनीकी शिक्षा के योग्य कार्यक्रम, छात्रवृत्तियां और प्रवेश अवसर खोजें।",
      language: "भाषा",

      badge: "छात्र प्रवेश सहायक",

      introTitle: "आइए आपके लिए सही प्रवेश विकल्प खोजें।",
      introText:
        "अपनी शैक्षणिक जानकारी और प्राथमिकताएं दर्ज करें। सिस्टम पात्रता की जांच करेगा और उपयुक्त कॉलेज तथा कार्यक्रम सुझाएगा।",

      studentInfo: "छात्र जानकारी",
      studentInfoText:
        "अपनी शैक्षणिक जानकारी और प्रवेश प्राथमिकताएं दर्ज करें।",

      qualification: "योग्यता",
      percentage: "प्रतिशत",
      subjects: "विषय",
      entranceExam: "प्रवेश परीक्षा",
      category: "श्रेणी",
      branch: "पसंदीदा शाखा",
      state: "पसंदीदा राज्य",
      city: "पसंदीदा शहर",
      budget: "अधिकतम बजट",

      hostel: "हॉस्टल आवश्यक है",
      government: "सरकारी कॉलेज को प्राथमिकता",

      findOptions: "मेरे विकल्प खोजें",
      finding: "सिफारिशें खोजी जा रही हैं...",

      recommendations: "अनुशंसित कार्यक्रम",
      suitable: "उपयुक्त प्रवेश विकल्प",
      found: "मिले।",

      whyMatch: "यह क्यों उपयुक्त है:",
      annualFee: "वार्षिक शुल्क",

      eligibility: "पात्रता",

      scholarships: "उपलब्ध छात्रवृत्तियां",
      noScholarships: "कोई उपयुक्त छात्रवृत्ति नहीं मिली।",
      deadline: "अंतिम तिथि",
      scholarshipWebsite: "छात्रवृत्ति वेबसाइट",

      events: "आगामी प्रवेश कार्यक्रम",
      eventsText:
        "महत्वपूर्ण आवेदन तिथियां, अंतिम तिथियां और काउंसलिंग कार्यक्रम।",

      start: "आरंभ",
      end: "समाप्ति",
      source: "स्रोत",

      loadingEvents: "प्रवेश कार्यक्रम लोड हो रहे हैं...",
      noEvents: "वर्तमान में कोई प्रवेश कार्यक्रम उपलब्ध नहीं है।",

      applicationStart: "आवेदन प्रारंभ",
      applicationDeadline: "आवेदन की अंतिम तिथि",
      counselling: "काउंसलिंग",

      footer: "बहुभाषी प्रवेश मार्गदर्शक • तकनीकी शिक्षा सहायता",
    },
  };

  const t = translations[language];

  // ============================================================
  // FORM HANDLING
  // ============================================================

  const handleChange = (event) => {
    const { name, value, type, checked } = event.target;

    setForm((previous) => ({
      ...previous,
      [name]: type === "checkbox" ? checked : value,
    }));
  };

  // ============================================================
  // RECOMMENDATIONS
  // ============================================================

  const findRecommendations = async (event) => {
    event.preventDefault();

    setLoading(true);
    setError("");
    setRecommendations([]);

    try {
      const response = await fetch(
        `${API_BASE_URL}/api/v1/recommendations`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
            Accept: "application/json",
          },
          body: JSON.stringify({
            ...form,
            percentage: Number(form.percentage),
            maximum_budget: Number(form.maximum_budget),
          }),
        }
      );

      const text = await response.text();

      let data = null;

      try {
        data = text ? JSON.parse(text) : null;
      } catch {
        throw new Error(
          "Backend returned an invalid JSON response."
        );
      }

      if (!response.ok) {
        const backendMessage =
          data?.detail ||
          data?.message ||
          `Server returned HTTP ${response.status}`;

        throw new Error(backendMessage);
      }

      console.log("Recommendations response:", data);

      setRecommendations(data?.recommendations || []);
    } catch (err) {
      console.error("Recommendation error:", err);

      setError(
        `Unable to get recommendations: ${
          err?.message || "Unknown error"
        }`
      );
    } finally {
      setLoading(false);
    }
  };

  // ============================================================
  // ADMISSION ROADMAP AND DOCUMENT CHECKLIST
  // ============================================================

  const loadRoadmap = async () => {
    setRoadmapLoading(true);
    setRoadmapError("");
    setDocumentError("");

    try {
      // Demo student profile ID from the development database.
      // Replace this with the authenticated student's ID when login is added.
      const data = await createRoadmap(form, 1);
      setRoadmap(data);

      const checklist =
        data?.documents?.documents ||
        (Array.isArray(data?.documents) ? data.documents : null) ||
        data?.document_checklist?.documents ||
        data?.documents_list ||
        [];
      setDocuments(Array.isArray(checklist) ? checklist : []);
    } catch (err) {
      console.error("Roadmap error:", err);
      setRoadmapError(err?.message || "Unable to generate the admission roadmap.");
      setRoadmap(null);
      setDocuments([]);
    } finally {
      setRoadmapLoading(false);
    }
  };

  const handleDocumentStatus = async (document, nextStatus) => {
    if (!document?.id) {
      setDocumentError(
        "This checklist item has no saved document ID yet. It can be viewed, but its status cannot be saved."
      );
      return;
    }

    setDocumentLoadingId(document.id);
    setDocumentError("");

    try {
      const updated = await updateDocumentStatus(document.id, nextStatus);
      setDocuments((previous) =>
        previous.map((item) =>
          item.id === document.id
            ? { ...item, ...updated, status: updated?.status || nextStatus }
            : item
        )
      );
    } catch (err) {
      console.error("Document status update error:", err);
      setDocumentError(err?.message || "Unable to update document status.");
    } finally {
      setDocumentLoadingId(null);
    }
  };

  // ============================================================
  // CHAT ASSISTANT
  // ============================================================

  const handleChatSubmit = async (event) => {
    event.preventDefault();
    const message = chatMessage.trim();
    if (!message || chatLoading) return;

    setChatError("");
    setChatLoading(true);
    setChatMessages((previous) => [...previous, { role: "user", text: message }]);
    setChatMessage("");

    try {
      const data = await sendChatMessage(message);
      const answer =
        data?.answer || data?.message || "I received your message, but no answer was returned.";
      setChatMessages((previous) => [...previous, { role: "assistant", text: answer }]);
    } catch (err) {
      console.error("Chat error:", err);
      setChatError(err?.message || "Unable to send your message.");
      setChatMessages((previous) => [
        ...previous,
        { role: "assistant", text: "Sorry, I could not process that message. Please try again." },
      ]);
    } finally {
      setChatLoading(false);
    }
  };

  // ============================================================
  // ADMISSION EVENTS
  // ============================================================

  useEffect(() => {
    async function loadAdmissionEvents() {
      try {
        setEventsLoading(true);
        setEventsError("");

        const response = await fetch(
          `${API_BASE_URL}/admission-events`,
          {
            method: "GET",
            headers: {
              Accept: "application/json",
            },
          }
        );

        // Read response first so we can see exactly
        // what the backend returned.
        const text = await response.text();

        let data = null;

        try {
          data = text ? JSON.parse(text) : null;
        } catch {
          throw new Error(
            `Backend returned invalid JSON. Response: ${text}`
          );
        }

        console.log("Admission events response:", data);

        if (!response.ok) {
          const backendMessage =
            data?.detail ||
            data?.message ||
            `Server returned HTTP ${response.status}`;

          throw new Error(backendMessage);
        }

        /*
          Support multiple possible backend response formats.

          Format 1:
          [
            {...},
            {...}
          ]

          Format 2:
          {
            "events": [
              {...},
              {...}
            ]
          }

          Format 3:
          {
            "admission_events": [
              {...},
              {...}
            ]
          }
        */

        let events = [];

        if (Array.isArray(data)) {
          events = data;
        } else if (Array.isArray(data?.events)) {
          events = data.events;
        } else if (Array.isArray(data?.admission_events)) {
          events = data.admission_events;
        }

        console.log("Processed admission events:", events);

        setAdmissionEvents(events);
      } catch (err) {
        console.error("Admission events error:", err);

        setAdmissionEvents([]);

        setEventsError(
          `Unable to load admission events: ${
            err?.message || "Unknown error"
          }`
        );
      } finally {
        setEventsLoading(false);
      }
    }

    loadAdmissionEvents();
  }, []);

  // ============================================================
  // DATE FORMAT
  // ============================================================

  const formatDate = (date) => {
    if (!date) {
      return "N/A";
    }

    const parsedDate = new Date(date);

    if (Number.isNaN(parsedDate.getTime())) {
      return "N/A";
    }

    const locale =
      language === "English"
        ? "en-IN"
        : language === "Telugu"
        ? "te-IN"
        : "hi-IN";

    return parsedDate.toLocaleDateString(locale, {
      day: "2-digit",
      month: "short",
      year: "numeric",
    });
  };

  // ============================================================
  // EVENT TYPE
  // ============================================================

  const getEventClass = (eventType) => {
    if (eventType === "Application Start") {
      return "event-start";
    }

    if (eventType === "Application Deadline") {
      return "event-deadline";
    }

    if (eventType === "Counselling") {
      return "event-counselling";
    }

    return "event-default";
  };

  const getEventType = (eventType) => {
    if (eventType === "Application Start") {
      return t.applicationStart;
    }

    if (eventType === "Application Deadline") {
      return t.applicationDeadline;
    }

    if (eventType === "Counselling") {
      return t.counselling;
    }

    return eventType;
  };

  // ============================================================
  // UI
  // ============================================================

  return (
    <div className="app">
      {/* ======================================================
          HEADER
      ======================================================= */}

      <header className="header">
        <div>
          <p className="brand-small">{t.brand}</p>

          <h1>{t.title}</h1>

          <p className="subtitle">{t.subtitle}</p>
        </div>

        <div className="language-box">
          <label htmlFor="language">{t.language}</label>

          <select
            id="language"
            value={language}
            onChange={(event) =>
              setLanguage(event.target.value)
            }
          >
            <option value="English">English</option>
            <option value="Telugu">Telugu</option>
            <option value="Hindi">Hindi</option>
          </select>
        </div>
      </header>

      {/* ======================================================
          MAIN
      ======================================================= */}

      <main className="main-content">
        {/* ====================================================
            INTRO
        ===================================================== */}

        <section className="intro-card">
          <span className="badge">{t.badge}</span>

          <h2>{t.introTitle}</h2>

          <p>{t.introText}</p>
        </section>

        {/* ====================================================
            STUDENT FORM
        ===================================================== */}

        <section className="form-card">
          <div className="section-heading">
            <h2>{t.studentInfo}</h2>

            <p>{t.studentInfoText}</p>
          </div>

          <form onSubmit={findRecommendations}>
            <div className="form-grid">
              {/* Qualification */}

              <div className="field">
                <label htmlFor="qualification">
                  {t.qualification}
                </label>

                <input
                  id="qualification"
                  name="qualification"
                  value={form.qualification}
                  onChange={handleChange}
                />
              </div>

              {/* Percentage */}

              <div className="field">
                <label htmlFor="percentage">
                  {t.percentage}
                </label>

                <input
                  id="percentage"
                  name="percentage"
                  type="number"
                  min="0"
                  max="100"
                  value={form.percentage}
                  onChange={handleChange}
                />
              </div>

              {/* Subjects */}

              <div className="field">
                <label htmlFor="subjects">
                  {t.subjects}
                </label>

                <input
                  id="subjects"
                  name="subjects"
                  value={form.subjects}
                  onChange={handleChange}
                  placeholder="Mathematics,Physics"
                />
              </div>

              {/* Entrance Exam */}

              <div className="field">
                <label htmlFor="entrance_exam">
                  {t.entranceExam}
                </label>

                <input
                  id="entrance_exam"
                  name="entrance_exam"
                  value={form.entrance_exam}
                  onChange={handleChange}
                  placeholder="JEE Main"
                />
              </div>

              {/* Category */}

              <div className="field">
                <label htmlFor="category">
                  {t.category}
                </label>

                <select
                  id="category"
                  name="category"
                  value={form.category}
                  onChange={handleChange}
                >
                  <option value="General">General</option>
                  <option value="OBC">OBC</option>
                  <option value="SC">SC</option>
                  <option value="ST">ST</option>
                </select>
              </div>

              {/* Branch */}

              <div className="field">
                <label htmlFor="preferred_branches">
                  {t.branch}
                </label>

                <input
                  id="preferred_branches"
                  name="preferred_branches"
                  value={form.preferred_branches}
                  onChange={handleChange}
                  placeholder="CSE,ECE"
                />
              </div>

              {/* State */}

              <div className="field">
                <label htmlFor="preferred_states">
                  {t.state}
                </label>

                <input
                  id="preferred_states"
                  name="preferred_states"
                  value={form.preferred_states}
                  onChange={handleChange}
                  placeholder="Andhra Pradesh"
                />
              </div>

              {/* City */}

              <div className="field">
                <label htmlFor="preferred_cities">
                  {t.city}
                </label>

                <input
                  id="preferred_cities"
                  name="preferred_cities"
                  value={form.preferred_cities}
                  onChange={handleChange}
                  placeholder="Test City"
                />
              </div>

              {/* Budget */}

              <div className="field">
                <label htmlFor="maximum_budget">
                  {t.budget}
                </label>

                <input
                  id="maximum_budget"
                  name="maximum_budget"
                  type="number"
                  min="0"
                  value={form.maximum_budget}
                  onChange={handleChange}
                />
              </div>
            </div>

            {/* Checkboxes */}

            <div className="checkbox-row">
              <label>
                <input
                  type="checkbox"
                  name="hostel_required"
                  checked={form.hostel_required}
                  onChange={handleChange}
                />

                {t.hostel}
              </label>

              <label>
                <input
                  type="checkbox"
                  name="government_college_preferred"
                  checked={
                    form.government_college_preferred
                  }
                  onChange={handleChange}
                />

                {t.government}
              </label>
            </div>

            {/* Submit */}

            <button
              className="primary-button"
              type="submit"
              disabled={loading}
            >
              {loading ? t.finding : t.findOptions}
            </button>
          </form>
        </section>

        {/* ====================================================
            RECOMMENDATION ERROR
        ===================================================== */}

        {error && (
          <div className="error-box">
            {error}
          </div>
        )}

        {/* ====================================================
            RECOMMENDATIONS
        ===================================================== */}

        {recommendations.length > 0 && (
          <section className="results-section">
            <div className="section-heading">
              <h2>{t.recommendations}</h2>

              <p>
                {recommendations.length} {t.suitable}
                {language === "English" &&
                recommendations.length !== 1
                  ? "s"
                  : ""}{" "}
                {t.found}
              </p>
            </div>

            <div className="results-grid">
              {recommendations.map((item, index) => (
                <article
                  className="recommendation-card"
                  key={`${item.college_id}-${item.program_id}-${index}`}
                >
                  {/* Match Score */}

                  <div className="score">
                    {item.match_score}
                    <span>/100</span>
                  </div>

                  <div className="card-content">
                    {/* Degree */}

                    <p className="card-label">
                      {item.degree}
                    </p>

                    {/* Program */}

                    <h3>{item.program_name}</h3>

                    {/* College */}

                    <p className="college-name">
                      {item.college_name}
                    </p>

                    {/* Details */}

                    <div className="details">
                      <span>{item.branch}</span>

                      <span>{item.city}</span>

                      <span>{item.state}</span>
                    </div>

                    {/* Fee */}

                    <p className="fee">
                      {t.annualFee}: ₹
                      {Number(
                        item.fee || 0
                      ).toLocaleString("en-IN")}
                    </p>

                    {/* Reasons */}

                    {item.reasons?.length > 0 && (
                      <div className="reasons">
                        <strong>{t.whyMatch}</strong>

                        <ul>
                          {item.reasons.map(
                            (reason, reasonIndex) => (
                              <li key={reasonIndex}>
                                {reason}
                              </li>
                            )
                          )}
                        </ul>
                      </div>
                    )}

                    {/* Eligibility */}

                    {item.eligibility && (
                      <div className="eligibility">
                        <strong>
                          {t.eligibility}:{" "}
                          {item.eligibility.status}
                        </strong>

                        {item.eligibility.explanation
                          ?.length > 0 && (
                          <ul>
                            {item.eligibility.explanation.map(
                              (
                                explanation,
                                explanationIndex
                              ) => (
                                <li
                                  key={
                                    explanationIndex
                                  }
                                >
                                  {explanation}
                                </li>
                              )
                            )}
                          </ul>
                        )}
                      </div>
                    )}

                    {/* Scholarships */}

                    {item.scholarships?.length > 0 ? (
                      <div className="scholarships">
                        <strong>
                          {t.scholarships}
                        </strong>

                        {item.scholarships.map(
                          (
                            scholarship,
                            scholarshipIndex
                          ) => (
                            <div
                              className="scholarship"
                              key={
                                scholarship.scholarship_id ||
                                scholarshipIndex
                              }
                            >
                              <h4>
                                {scholarship.name}
                              </h4>

                              <p>
                                {scholarship.provider}
                              </p>

                              {scholarship.description && (
                                <p>
                                  {
                                    scholarship.description
                                  }
                                </p>
                              )}

                              {scholarship.application_deadline && (
                                <small>
                                  {t.deadline}:{" "}
                                  {formatDate(
                                    scholarship.application_deadline
                                  )}
                                </small>
                              )}

                              {scholarship.website && (
                                <p>
                                  <a
                                    href={
                                      scholarship.website
                                    }
                                    target="_blank"
                                    rel="noreferrer"
                                  >
                                    {
                                      t.scholarshipWebsite
                                    }
                                  </a>
                                </p>
                              )}
                            </div>
                          )
                        )}
                      </div>
                    ) : (
                      <div className="no-scholarships">
                        <small>
                          {t.noScholarships}
                        </small>
                      </div>
                    )}
                  </div>
                </article>
              ))}
            </div>
          </section>
        )}

        {/* ====================================================
            PERSONALIZED ADMISSION ROADMAP
        ===================================================== */}

        <section className="form-card" style={{ marginTop: "28px" }}>
          <div className="section-heading">
            <h2>My Admission Roadmap</h2>
            <p>Generate a personalized action plan, readiness score, and document checklist using your student details.</p>
          </div>

          <button
            className="primary-button"
            type="button"
            onClick={loadRoadmap}
            disabled={roadmapLoading}
          >
            {roadmapLoading ? "Generating roadmap..." : "Generate My Roadmap"}
          </button>

          <p style={{ fontSize: "0.9rem", marginTop: "12px", color: "#666" }}>
            Development mode: this currently uses test student profile ID 1.
          </p>

          {roadmapError && <div className="error-box">{roadmapError}</div>}

          {roadmap && (
            <div style={{ marginTop: "20px" }}>
              <div className="section-heading">
                <h3>Admission Readiness</h3>
                <p>
                  Score: <strong>{roadmap?.readiness?.score ?? roadmap?.readiness_score ?? roadmap?.readiness?.readiness_score ?? "N/A"}</strong>
                  {roadmap?.readiness?.level || roadmap?.readiness_level
                    ? ` — ${roadmap?.readiness?.level || roadmap?.readiness_level}`
                    : ""}
                </p>
                {roadmap?.next_action && <p><strong>Next action:</strong> {roadmap.next_action}</p>}
              </div>

              {Array.isArray(roadmap.steps) && roadmap.steps.length > 0 && (
                <div className="events-grid">
                  {roadmap.steps.map((step, index) => (
                    <article className="event-card" key={step.id || step.title || step.name || index}>
                      <div className="event-header">
                        <span className="event-type">Step {step.step_number || step.number || index + 1}</span>
                        <span className="academic-year">{step.status || "Pending"}</span>
                      </div>
                      <h3>{step.title || step.name || step.label || `Admission step ${index + 1}`}</h3>
                      {(step.description || step.details || step.action) && (
                        <p>{step.description || step.details || step.action}</p>
                      )}
                    </article>
                  ))}
                </div>
              )}

              <div style={{ marginTop: "24px" }}>
                <div className="section-heading">
                  <h3>Document Checklist</h3>
                  <p>
                    {roadmap?.documents?.completed_documents ?? documents.filter((item) => item.status === "Completed").length} completed of {roadmap?.documents?.total_documents ?? documents.length} documents.
                  </p>
                </div>

                {documentError && <div className="error-box">{documentError}</div>}

                {documents.length === 0 ? (
                  <div className="loading-box">No document checklist items were returned. Please check the roadmap API response.</div>
                ) : (
                  <div className="events-grid">
                    {documents.map((document, index) => (
                      <article className="event-card" key={document.id || document.document_type || index}>
                        <div className="event-header">
                          <span className="event-type">{document.required ? "Required" : "Optional"}</span>
                          <span className="academic-year">{document.status || "Pending"}</span>
                        </div>
                        <h3>{document.document_type || document.name || "Document"}</h3>
                        {document.description && <p>{document.description}</p>}
                        <div style={{ display: "flex", gap: "8px", flexWrap: "wrap", marginTop: "12px" }}>
                          <button
                            className="primary-button"
                            type="button"
                            disabled={!document.id || documentLoadingId === document.id || document.status === "Completed"}
                            onClick={() => handleDocumentStatus(document, "Completed")}
                          >
                            {documentLoadingId === document.id ? "Saving..." : "Mark completed"}
                          </button>
                          <button
                            type="button"
                            disabled={!document.id || documentLoadingId === document.id || document.status !== "Completed"}
                            onClick={() => handleDocumentStatus(document, "Pending")}
                          >
                            Mark pending
                          </button>
                        </div>
                        {!document.id && <small>This item is not linked to a saved document record, so its status cannot be changed yet.</small>}
                      </article>
                    ))}
                  </div>
                )}
              </div>
            </div>
          )}
        </section>

        {/* ====================================================
            ADMISSION CHAT ASSISTANT
        ===================================================== */}

        <section className="form-card" style={{ marginTop: "28px" }}>
          <div className="section-heading">
            <h2>Admission Chat Assistant</h2>
            <p>Ask questions about admissions, eligibility, programs, or scholarships. You can write in English, Telugu, or Hindi.</p>
          </div>

          <div
            role="log"
            aria-live="polite"
            style={{ display: "flex", flexDirection: "column", gap: "10px", marginBottom: "16px", maxHeight: "340px", overflowY: "auto" }}
          >
            {chatMessages.length === 0 && (
              <p style={{ color: "#666" }}>Example: Which programs match my profile? How can I find scholarships?</p>
            )}
            {chatMessages.map((message, index) => (
              <div
                key={`${message.role}-${index}`}
                style={{
                  alignSelf: message.role === "user" ? "flex-end" : "flex-start",
                  maxWidth: "85%",
                  padding: "12px 14px",
                  borderRadius: "12px",
                  background: message.role === "user" ? "#e8edff" : "#f2f3f7",
                  whiteSpace: "pre-wrap",
                  overflowWrap: "anywhere",
                }}
              >
                <strong>{message.role === "user" ? "You" : "Admission Assistant"}</strong>
                <p style={{ margin: "6px 0 0" }}>{message.text}</p>
              </div>
            ))}
          </div>

          {chatError && <div className="error-box">{chatError}</div>}

          <form onSubmit={handleChatSubmit} style={{ display: "flex", gap: "10px", flexWrap: "wrap" }}>
            <input
              aria-label="Your admission question"
              value={chatMessage}
              onChange={(event) => setChatMessage(event.target.value)}
              placeholder="Type your admission question..."
              style={{ flex: "1 1 260px", minWidth: 0 }}
              disabled={chatLoading}
            />
            <button className="primary-button" type="submit" disabled={chatLoading || !chatMessage.trim()}>
              {chatLoading ? "Sending..." : "Send message"}
            </button>
          </form>
        </section>

        {/* ====================================================
            ADMISSION EVENTS
        ===================================================== */}

        <section className="events-section">
          <div className="section-heading">
            <h2>{t.events}</h2>

            <p>{t.eventsText}</p>
          </div>

          {/* Loading */}

          {eventsLoading && (
            <div className="loading-box">
              {t.loadingEvents}
            </div>
          )}

          {/* Error */}

          {eventsError && (
            <div className="error-box">
              {eventsError}
            </div>
          )}

          {/* No Events */}

          {!eventsLoading &&
            !eventsError &&
            admissionEvents.length === 0 && (
              <div className="loading-box">
                {t.noEvents}
              </div>
            )}

          {/* Events */}

          {!eventsLoading &&
            !eventsError &&
            admissionEvents.length > 0 && (
              <div className="events-grid">
                {admissionEvents.map(
                  (event, index) => (
                    <article
                      className={`event-card ${getEventClass(
                        event.event_type
                      )}`}
                      key={
                        event.id ||
                        `${event.event_type}-${index}`
                      }
                    >
                      {/* Event Header */}

                      <div className="event-header">
                        <span className="event-type">
                          {getEventType(
                            event.event_type
                          )}
                        </span>

                        <span className="academic-year">
                          {event.academic_year}
                        </span>
                      </div>

                      {/* Description */}

                      <h3>
                        {event.description ||
                          "Admission Event"}
                      </h3>

                      {/* Dates */}

                      <div className="event-dates">
                        <div>
                          <span>{t.start}</span>

                          <strong>
                            {formatDate(
                              event.start_date
                            )}
                          </strong>
                        </div>

                        <div>
                          <span>{t.end}</span>

                          <strong>
                            {formatDate(
                              event.end_date
                            )}
                          </strong>
                        </div>
                      </div>

                      {/* Source */}

                      {event.source_document && (
                        <small className="event-source">
                          {t.source}:{" "}
                          {event.source_document}
                        </small>
                      )}
                    </article>
                  )
                )}
              </div>
            )}
        </section>
      </main>

      {/* ======================================================
          FOOTER
      ======================================================= */}

      <footer>
        <p>{t.footer}</p>
      </footer>
    </div>
  );
}

export default App;