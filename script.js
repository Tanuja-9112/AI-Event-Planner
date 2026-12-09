
document.addEventListener("DOMContentLoaded", function () {

    const generateBtn = document.getElementById("generateBtn");
    const resetBtn = document.getElementById("resetBtn");

    generateBtn.addEventListener("click", async function () {

        const event = document.getElementById("event").value;
        const date = document.getElementById("date").value;
        const budget = document.getElementById("budget").value;
        const guests = document.getElementById("guests").value;
        const results = document.getElementById("results");

        if (!date || !budget || !guests ||
            Number(budget) <= 0 || Number(guests) <= 0) {
            alert("Please fill all event details correctly!");
            return;
        }

        results.innerHTML = "<h3>AI Agents are working...</h3>";

        try {
            const response = await fetch("/generate", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    event: event,
                    date: date,
                    budget: budget,
                    guests: guests
                })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.error || "Something went wrong");
            }

            results.innerHTML = `
                <h2>Event Plan Generated Successfully!</h2>

                <div class="agent-card">
                    <h3>1. Mastermind Agent</h3>
                    <ul>
                        ${data.mastermind.map(task => `<li>${task}</li>`).join("")}
                    </ul>
                </div>

                <div class="agent-card">
                    <h3>2. Workhorse Agent</h3>
                    <h4>Budget Allocation</h4>
                    <ul>
                        ${Object.entries(data.workhorse.budget_split)
                            .map(([name, amount]) =>
                                `<li>${name}: ₹${Number(amount).toFixed(2)}</li>`
                            ).join("")}
                    </ul>

                    <h4>Event Schedule</h4>
                    <ul>
                        ${data.workhorse.schedule.map(item =>
                            `<li>${item.time} - ${item.activity}</li>`
                        ).join("")}
                    </ul>

                    <h4>Checklist</h4>
                    <ul>
                        ${data.workhorse.checklist.map(item =>
                            `<li>${item}</li>`
                        ).join("")}
                    </ul>
                </div>

                <div class="agent-card">
                    <h3>3. Devil's Advocate Agent</h3>
                    <h4>Status: ${data.devils_advocate.status}</h4>
                    <ul>
                        ${data.devils_advocate.issues.length
                            ? data.devils_advocate.issues.map(issue =>
                                `<li>${issue}</li>`
                            ).join("")
                            : "<li>No issues found. Plan approved!</li>"
                        }
                    </ul>
                </div>
            `;

        } catch (error) {
            results.innerHTML = `<p>Error: ${error.message}</p>`;
        }
    });

    // RESET BUTTON
    resetBtn.addEventListener("click", function () {

        document.getElementById("event").selectedIndex = 0;
        document.getElementById("date").value = "";
        document.getElementById("budget").value = "";
        document.getElementById("guests").value = "";
        document.getElementById("results").innerHTML = "";

        alert("Form reset successfully!");
    });

});
