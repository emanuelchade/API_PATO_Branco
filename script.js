fetch('https://api-demo-pb.onrender.com/api/bairros')
    .then(response => response.json())
    .then(data => {
        const container = document.getElementById('bairros');
        data.forEach(bairro => {
            const div = document.createElement('div');
            div.innerHTML = `<h2>${bairro.nome}</h2>
                             <p>População: ${bairro.populacao}</p>
                             <p>${bairro.descricao}</p>`;
            container.appendChild(div);
        });
    });
