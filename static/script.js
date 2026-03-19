const form = document.getElementById("urlForm");
const loader = document.getElementById("loader");

const result = document.getElementById("result");
const prediction = document.getElementById("prediction");
const risk = document.getElementById("risk");
const percent = document.getElementById("percent");
const reasons = document.getElementById("reasons");

form.addEventListener("submit", async e=>{
    e.preventDefault();

    loader.style.display="block";
    result.classList.add("hidden");

    speak("Analyzing website");

    const res = await fetch("/check_url",{
        method:"POST",
        headers:{"Content-Type":"application/json"},
        body:JSON.stringify({url:form.url.value})
    });

    const {task_id} = await res.json();

    let data;
    while(true){
        const r = await fetch(`/get_result/${task_id}`);
        data = await r.json();
        if(!data.status) break;
        await new Promise(r=>setTimeout(r,500));
    }

    loader.style.display="none";

    prediction.innerText = data.prediction;
    risk.innerText = "Risk Level: "+data.risk;
    percent.innerText = "Fraud Probability: "+data.risk_percent+"%";

    reasons.innerHTML="";
    data.reasons.forEach(r=>{
        const li=document.createElement("li");
        li.innerText=r;
        reasons.appendChild(li);
    });

    result.classList.remove("hidden");

    speak(data.prediction);
});

function speak(text){
    const u=new SpeechSynthesisUtterance(text);
    speechSynthesis.cancel();
    speechSynthesis.speak(u);
}

async function addReview(){
    const name=document.getElementById("name").value;
    const text=document.getElementById("reviewText").value;

    await fetch("/add_review",{
        method:"POST",
        headers:{"Content-Type":"application/json"},
        body:JSON.stringify({name,text})
    });

    location.reload();
}