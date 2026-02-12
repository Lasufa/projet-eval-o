document.addEventListener('submit', function(e) {
    e.preventDefault();
    // Récupérer toutes les entrées de notes
    const grille_rempli = {
        'criteres': [],
        'livrables': [],
        'bonus': [],
        'github': {}
    };
    const pts_par_etudiant = {};

    // CRITÈRES
    const critere_row = document.querySelectorAll('.critere-row');
    if (critere_row){
        critere_row.forEach(element => {
            const inputs = element.querySelectorAll('input');
            inputs.forEach(input => {
                const id_critere = input.getAttribute('data-id-critere');
                const id_etu = input.getAttribute('data-id-etu');
                let note = Number(input.value);
                if (isNaN(note)) note = 0;
                grille_rempli['criteres'].push({
                    'id_critere': id_critere,
                    'id_etu': id_etu,
                    'note': note
                });
                pts_par_etudiant[id_etu] = (pts_par_etudiant[id_etu] || 0) + note;
            });
        });
    }

    // LIVRABLES
    const livrable_row = document.querySelectorAll('.livrable-row')
    if (livrable_row){
        livrable_row.forEach(element => {
            const inputs = element.querySelectorAll('input');
            inputs.forEach(input => {
                const id_livrable = input.getAttribute('data-id-livrable');
                const id_etu = input.getAttribute('data-id-etu');
                let note = Number(input.value);
                if (isNaN(note)) note = 0;
                grille_rempli['livrables'].push({
                    'id_livrable': id_livrable,
                    'id_etu': id_etu,
                    'note': note
                });
                pts_par_etudiant[id_etu] = (pts_par_etudiant[id_etu] || 0) + note;
            });
        });
    }

    // BONUS
    const bonus_row = document.querySelectorAll('.bonus-row');
    if (bonus_row){
        bonus_row.forEach(element => {
            const inputs = element.querySelectorAll('input');
            inputs.forEach(input => {
                const id_bonus = input.getAttribute('data-id-bonus');
                const id_etu = input.getAttribute('data-id-etu');
                let note = Number(input.value);
                if (isNaN(note)) note = 0;
                grille_rempli['bonus'].push({
                    'id_bonus': id_bonus,
                    'id_etu': id_etu,
                    'note': note
                });
                pts_par_etudiant[id_etu] = (pts_par_etudiant[id_etu] || 0) + note;
            });
        });
    }

    // GITHUB : groupe + étudiants
    const git_inputs = document.querySelectorAll('.git');
    git_inputs.forEach(input => {
        const id_etu = input.getAttribute('data-id-etu'); // "0" pour le groupe
        let note = Number(input.value);
        if (isNaN(note)) note = 0;

        grille_rempli['github'][id_etu] = note;
        pts_par_etudiant[id_etu] = (pts_par_etudiant[id_etu] || 0) + note;
    });

    // Mise à jour visuelle des totaux / notes sur 20
    Object.entries(pts_par_etudiant).forEach(([id_etu, nbpts]) => {
        const total = document.querySelector(`.total[data-id-etu='${id_etu}']`);
        const note_finale = document.querySelector(`.final-grade[data-id-etu='${id_etu}']`);

        // Pour certains id (ex: groupe) il n'y a pas toujours de final-grade dans le DOM
        if (!total || !note_finale) {
            return;
        }

        const isGroupe = (id_etu === "0");
        const max_pts = isGroupe
            ? Number(document.getElementById('total_groupe').value)
            : Number(document.getElementById('total_individuel').value);

        nbpts = Number(nbpts);
        if (max_pts - nbpts < 0){
            nbpts = max_pts;
        }

        total.textContent = String(nbpts.toFixed(2)) + " / " + String(max_pts.toFixed(2));
        note_finale.textContent = total_sur_20(nbpts, max_pts).toFixed(2) + " / 20";
        pts_par_etudiant[id_etu] = nbpts.toFixed(2);
    });

    // Envoi au serveur
    fetch('/update_grille', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            grille: grille_rempli,
            total_par_etudiant: pts_par_etudiant,
            num_evaluation: document.getElementById('num_evaluation').value,
            id_groupe: document.getElementById('id_groupe').value
        })
    })
    .then(response => response.json())
    .then(data => {
        if(data.success){
        } else {
            console.error(data.error);
            alert("Erreur serveur : " + data.error);
        }
    })
    .catch(error => console.error('Fetch error:', error));
});

function total_sur_20(nb_pts, total_pts) {
    return (nb_pts / total_pts) * 20;
}
