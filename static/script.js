function analyze(){

let text = document.getElementById("textInput").value;

if(text.length === 0){
alert("Please enter how you feel about your exams");
return;
}

fetch("/predict",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({text:text})

})

.then(response => response.json())

.then(data => {

document.getElementById("result").innerHTML =

"<h3>Anxiety Level: "+data.anxiety_level+"</h3>" +
"<p>"+data.advice+"</p>";

});

}