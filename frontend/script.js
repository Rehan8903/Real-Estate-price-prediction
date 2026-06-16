async function predictPrice() {

    const btn = document.getElementById("btn");
    const loader = document.getElementById("loader");
    const result = document.getElementById("result");

    const data = {
        avg_area_income: parseFloat(document.getElementById("income").value),
        avg_area_house_age: parseFloat(document.getElementById("age").value),
        avg_area_number_of_rooms: parseFloat(document.getElementById("rooms").value),
        avg_area_number_of_bedrooms: parseFloat(document.getElementById("bedrooms").value),
        area_population: parseFloat(document.getElementById("population").value)
    };

    // Basic validation
    for (let key in data) {
        if (isNaN(data[key])) {
            result.innerText = "⚠️ Please fill all fields correctly";
            return;
        }
    }

    try {
        btn.disabled = true;
        loader.classList.remove("hidden");
        result.innerText = "";

        const response = await fetch("http://127.0.0.1:8000/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        if (!response.ok) {
            throw new Error("Server error");
        }

        const resultData = await response.json();

        result.innerText =
            "🏡 Predicted Price: $" +
            resultData.predicted_price.toFixed(2);

    } catch (error) {
        result.innerText = "❌ Error: Could not get prediction";
    } finally {
        btn.disabled = false;
        loader.classList.add("hidden");
    }
}