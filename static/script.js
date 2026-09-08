function updateSlider(sliderId) {
    const slider = document.querySelector("#" + sliderId);
    const badge = document.querySelector("#" + sliderId + "_val");


    badge.textContent = slider.value;

    const min = Number(slider.min);
    const max = Number(slider.max);
    const value = Number(slider.value);
    const percent = ((value - min) / (max - min)) * 100;

    badge.style.left = percent + "%";
}


const sliderIds = [
    "Hours_Studied",
    "Attendance",
    "Sleep_Hours",
    "Previous_Scores",
    "Tutoring_Sessions",
    "Physical_Activity"
];

sliderIds.forEach((id) => {
    document.querySelector("#" + id).addEventListener("input", () => updateSlider(id));
    updateSlider(id);
});


const form = document.querySelector("#prediction-form");
const resultBox = document.querySelector("#result-box");
const button = document.querySelector("#predict-btn");


// ZAROORI FIX: pehle yahan "http://127.0.0.1:8000/predict" hardcoded tha —
// ye sirf tumhare apne laptop par kaam karta, Railway par nahi.
// "/predict" (bina http://127.0.0.1:8000 ke) ek "relative URL" hai —
// iska matlab hai "isi domain/address par jitna bhi chal rahe ho, wahi
// /predict try karo". Chunke ab FastAPI khud is HTML file ko serve
// kar raha hai, browser automatically sahi address (chahe localhost ho
// ya Railway ka live link) use kar lega. Ek hi line, dono jagah kaam karti hai.
const API_URL = "/predict";


form.addEventListener("submit", async (event) => {


    event.preventDefault();


    resultBox.classList.remove("success", "error");
    resultBox.textContent = "";


    button.disabled = true;
    button.textContent = "Predicting...";


    const formData = {
        Hours_Studied: Number(document.querySelector("#Hours_Studied").value),
        Attendance: Number(document.querySelector("#Attendance").value),
        Parental_Involvement: document.querySelector("#Parental_Involvement").value,
        Access_to_Resources: document.querySelector("#Access_to_Resources").value,
        Extracurricular_Activities: document.querySelector("#Extracurricular_Activities").value,
        Sleep_Hours: Number(document.querySelector("#Sleep_Hours").value),
        Previous_Scores: Number(document.querySelector("#Previous_Scores").value),
        Motivation_Level: document.querySelector("#Motivation_Level").value,
        Internet_Access: document.querySelector("#Internet_Access").value,
        Tutoring_Sessions: Number(document.querySelector("#Tutoring_Sessions").value),
        Family_Income: document.querySelector("#Family_Income").value,
        Teacher_Quality: document.querySelector("#Teacher_Quality").value,
        School_Type: document.querySelector("#School_Type").value,
        Peer_Influence: document.querySelector("#Peer_Influence").value,
        Physical_Activity: Number(document.querySelector("#Physical_Activity").value),
        Learning_Disabilities: document.querySelector("#Learning_Disabilities").value,
        Parental_Education_Level: document.querySelector("#Parental_Education_Level").value,
        Distance_from_Home: document.querySelector("#Distance_from_Home").value,
        Gender: document.querySelector("#Gender").value
    };


    try {

        const response= await fetch(API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(formData)
        });


        if (!response.ok) {
            throw new Error(`Server responded with status ${response.status}`);
        }

        const data = await response.json();


        resultBox.textContent = `Estimated Exam Score: ${data.predicted_exam_score}`;
        resultBox.classList.add("success");

    } catch (error) {
        console.log("Prediction failed:", error);
        resultBox.textContent = "Something went wrong. Please try again.";
        resultBox.classList.add("error");

    } finally {
        button.disabled = false;
        button.textContent = "Predict Exam Score";
    }
});
