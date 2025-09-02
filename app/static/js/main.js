document.getElementById('prediction-form').addEventListener('submit', function(e) {
    e.preventDefault();

    const date = document.getElementById('date').value;
    const league = document.getElementById('league').value;
    const bet_type = document.getElementById('bet_type').value;

    fetch('/predict', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ date, league, bet_type }),
    })
    .then(response => response.json())
    .then(data => {
        const predictionsDiv = document.getElementById('predictions');
        predictionsDiv.innerHTML = '';

        if (data.length === 0) {
            predictionsDiv.innerHTML = '<p>No predictions found for the selected criteria.</p>';
            return;
        }

        const table = document.createElement('table');
        table.classList.add('table', 'table-striped');

        const thead = document.createElement('thead');
        let headerRow = '<tr><th>Home Team</th><th>Away Team</th>';
        if (bet_type === 'classic') {
            headerRow += '<th>1</th><th>N</th><th>2</th>';
        } else if (bet_type === 'goal_nogoal') {
            headerRow += '<th>Goal</th><th>No Goal</th>';
        } else if (bet_type === 'over_under') {
            headerRow += '<th>Over 2.5</th><th>Under 2.5</th>';
        }
        headerRow += '</tr>';
        thead.innerHTML = headerRow;
        table.appendChild(thead);

        const tbody = document.createElement('tbody');
        data.forEach(prediction => {
            const row = document.createElement('tr');
            let rowContent = `<td>${prediction.team1}</td><td>${prediction.team2}</td>`;
            if (bet_type === 'classic') {
                rowContent += `<td>${prediction.odd1}</td><td>${prediction.oddN}</td><td>${prediction.odd2}</td>`;
            } else {
                rowContent += `<td>${prediction.odd1}</td><td>${prediction.odd2}</td>`;
            }
            row.innerHTML = rowContent;
            tbody.appendChild(row);
        });
        table.appendChild(tbody);

        predictionsDiv.appendChild(table);
    })
    .catch(error => {
        console.error('Error:', error);
        const predictionsDiv = document.getElementById('predictions');
        predictionsDiv.innerHTML = '<p>An error occurred while fetching predictions.</p>';
    });
});
