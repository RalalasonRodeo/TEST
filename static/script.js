const makeSelect = document.getElementById('make');
const modelSelect = document.getElementById('model');
const trimSelect = document.getElementById('trim');
const yearSelect = document.getElementById('year');

// 1. Mise à jour des modèles selon la marque
makeSelect.addEventListener('change', function() {
    modelSelect.innerHTML = '<option value="">-- Select Model --</option>';
    trimSelect.innerHTML = '<option value="">-- Select Trim --</option>';
    yearSelect.innerHTML = '<option value="">-- Select Year --</option>';

    if (this.value && carData[this.value]) {
        Object.keys(carData[this.value]).forEach(model => {
            let opt = document.createElement('option');
            opt.value = model;
            opt.textContent = model;
            modelSelect.appendChild(opt);
        });
    }
});

// 2. Mise à jour des trims et years selon le modèle
modelSelect.addEventListener('change', function() {
    trimSelect.innerHTML = '<option value="">-- Select Trim --</option>';
    yearSelect.innerHTML = '<option value="">-- Select Year --</option>';

    let make = makeSelect.value;
    if (make && this.value && carData[make][this.value]) {
        carData[make][this.value].trims.forEach(trim => {
            let opt = document.createElement('option');
            opt.value = trim;
            opt.textContent = trim;
            trimSelect.appendChild(opt);
        });

        carData[make][this.value].years.forEach(year => {
            let opt = document.createElement('option');
            opt.value = year;
            opt.textContent = year;
            yearSelect.appendChild(opt);
        });
    }
});

// 3. Envoi de la prédiction
document.getElementById('predict-form').addEventListener('submit', async (e) => {
    e.preventDefault();

    const form = e.target;
    const data = {
        year: parseInt(form.year.value),
        make: form.make.value,
        model: form.model.value,
        miles: parseFloat(form.miles.value),
        trim: form.trim.value
    };

    const response = await fetch('/predict', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data)
    });

    const result = await response.json();
    const resultDiv = document.getElementById('result');
    if (result.prediction) {
        resultDiv.textContent = `💰 Estimated Price: ${result.prediction} $`;
        resultDiv.style.color = 'green';
    } else {
        resultDiv.textContent = `❌ Error: ${result.error}`;
        resultDiv.style.color = 'red';
    }
});
