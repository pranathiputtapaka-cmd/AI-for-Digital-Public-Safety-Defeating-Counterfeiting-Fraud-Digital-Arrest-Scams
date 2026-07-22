async function checkScam(){

    let message=document.getElementById("message").value;

    if(message.trim()==""){
        alert("Please enter a message.");
        return;
    }

    document.getElementById("result").innerHTML=
    "<p class='loading'>Checking...</p>";

    let response=await fetch("http://127.0.0.1:5000/detect",{

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({
            message:message
        })

    });

    let data=await response.json();

    let cls=data.verdict.includes("Scam") ? "scam" : "safe";

    document.getElementById("result").innerHTML=
    `
    <h2 class="${cls}">${data.verdict}</h2>
    <h3>Risk Score : ${data.risk_score}%</h3>
    `;
}