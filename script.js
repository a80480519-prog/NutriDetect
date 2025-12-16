function predict() {
    let condition = document.getElementById("condition").value;

    if (condition.trim() === "") {
        alert("Please enter your symptoms");
        return;
    }

    fetch("/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ condition: condition })
    })
    .then(res => res.json())
    .then(data => {
        let out = document.getElementById("output");
        out.innerHTML = "";

        if (data.error) {
            out.innerHTML = `<p class="error">${data.error}</p>`;
            return;
        }

        out.innerHTML = `
            <div class="card">
                <img src="/static/images/${data.image}" class="result-img">

                <div class="card-content">
                    <h2>${data.vitamin}</h2>

                    <div class="info-row">
                        <p><b>🥗 Foods:</b> ${data.foods.join(", ")}</p>
                        <p><b>💡 Health Tip:</b> ${data.tips}</p>
                    </div>
                </div>
            </div>
        `;
    })
    .catch(() => {
        alert("Server error!");
    });
}
