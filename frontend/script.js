const BASE_URL = "http://127.0.0.1:8000/api/v1";

async function loadSummary() {
    const response = await fetch(`${BASE_URL}/sales/summary`);
    const data = await response.json();

    document.getElementById("totalRevenue").innerText = data.total_revenue;
    document.getElementById("totalQuantity").innerText = data.total_quantity;
}

document.getElementById("saleForm").addEventListener("submit", async function(event) {
    event.preventDefault();

    const saleData = {
        date: document.getElementById("date").value,
        product_name: document.getElementById("product_name").value,
        revenue: parseFloat(document.getElementById("revenue").value),
        quantity: parseInt(document.getElementById("quantity").value)
    };

    await fetch(`${BASE_URL}/sales/add`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(saleData)
    });

    loadSummary(); // auto refresh
    this.reset();
});

// Load summary on page load
loadSummary();

async function loadExpenseSummary() {
    const response = await fetch(`${BASE_URL}/expenses/summary`);
    const data = await response.json();

    document.getElementById("totalExpense").innerText = data.total_expense;
}
loadExpenseSummary();

async function loadAllSales() {
    const response = await fetch(`${BASE_URL}/sales/all`);
    const sales = await response.json();

    const table = document.getElementById("salesTable");
    table.innerHTML = "";

    sales.forEach(sale => {
        const row = `
            <tr>
                <td>${sale.id}</td>
                <td>${sale.date}</td>
                <td>${sale.product_name}</td>
                <td>${sale.revenue}</td>
                <td>${sale.quantity}</td>
            </tr>
        `;
        table.innerHTML += row;
    });
}
loadAllSales();
