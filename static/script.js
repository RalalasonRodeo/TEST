// document.getElementById('predict-form').addEventListener('submit', async (e) => {
//     e.preventDefault();

//     const form = e.target;
//     const data = {
//         year: parseInt(form.year.value),
//         make: form.make.value,
//         model: form.model.value,
//         miles: parseFloat(form.miles.value),
//         trim: form.trim.value
//     };

//     const response = await fetch('/predict', {
//         method: 'POST',
//         headers: {
//             'Content-Type': 'application/json'
//         },
//         body: JSON.stringify(data)
//     });

//     const result = await response.json();
//     const resultDiv = document.getElementById('result');
//     if (result.prediction) {
//         resultDiv.textContent = `💰 Prix estimé : ${result.prediction} $`;
//     } else {
//         resultDiv.textContent = `❌ Erreur : ${result.error}`;
//         resultDiv.style.color = 'red';
//     }
// });
