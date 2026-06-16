async function predictPrice() {

    const data = {

        avg_area_income:
            parseFloat(document.getElementById("income").value),

        avg_area_house_age:
            parseFloat(document.getElementById("age").value),

        avg_area_number_of_rooms:
            parseFloat(document.getElementById("rooms").value),

        avg_area_number_of_bedrooms:
            parseFloat(document.getElementById("bedrooms").value),

        area_population:
            parseFloat(document.getElementById("population").value)
    };

    const response = await fetch(
        "http://127.0.0.1:8000/predict",
        {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        }
    );

    const result = await response.json();

    document.getElementById("result").innerText =
        "Predicted Price: $" +
        result.predicted_price.toFixed(2);
}