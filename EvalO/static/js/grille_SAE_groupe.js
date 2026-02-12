document.addEventListener('submit', function(e) {
    e.preventDefault();
    
    const grille_rempli = {
        'criteres': [],
        'livrables': [],
        'bonus': [],
        'github': {}
    };
    const pts_par_etudiant = {};

    // 1. CRITÈRES
    const critere_row = document.querySelectorAll('.critere-row');
    critere_row.forEach(element => {
        const inputs = element.querySelectorAll('input');
        inputs.forEach(input => {
            const id_critere = input.getAttribute('data-id-critere');
            const id_etu = input.getAttribute('data-id-etu');
            const note = Number(input.value) || 0;
            if (id_critere) {
                grille_rempli['criteres'].push({
                    'id_critere': id_critere,
                    'id_etu': id_etu,
                    'note': note
                });
            }
            pts_par_etudiant[id_etu] = (pts_par_etudiant[id_etu] || 0) + note;
        });
    });

    // 2. LIVRABLES
    const livrable_row = document.querySelectorAll('.livrable-row');
    livrable_row.forEach(element => {
        const inputs = element.querySelectorAll('input');
        inputs.forEach(input => {
            const id_livrable = input.getAttribute('data-id-livrable');
            const id_etu = input.getAttribute('data-id-etu');
            const note = Number(input.value) || 0;
            if (id_livrable) {
                grille_rempli['livrables'].push({
                    'id_livrable': id_livrable,
                    'id_etu': id_etu,
                    'note': note
                });
            }
            pts_par_etudiant[id_etu] = (pts_par_etudiant[id_etu] || 0) + note;
        });
    });

    // 3. BONUS
    const bonus_row = document.querySelectorAll('.bonus-row');
    bonus_row.forEach(element => {
        const inputs = element.querySelectorAll('input');
        inputs.forEach(input => {
            const id_bonus = input.getAttribute('data-id-bonus');
            const id_etu = input.getAttribute('data-id-etu');
            const note = Number(input.value) || 0;
            if (id_bonus) {
                grille_rempli['bonus'].push({
                    'id_bonus': id_bonus,
                    'id_etu': id_etu,
                    'note': note
                });
            }
            pts_par_etudiant[id_etu] = (pts_par_etudiant[id_etu] || 0) + note;
        });
    });

    // 4. GITHUB
    const git_inputs = document.querySelectorAll('.git');
    git_inputs.forEach(input => {
        const id_etu = input.getAttribute('data-id-etu');
        const note = Number(input.value) || 0;
        grille_rempli['github'][id_etu] = note;
        pts_par_etudiant[id_etu] = (pts_par_etudiant[id_etu] || 0) + note;
    });

    // 5. AFFICHAGE CORRIGÉ (GROUPE + ÉTUDIANTS)
    const total_groupe = Number(document.getElementById('total_groupe')?.value || 0);
    const total_individuel = Number(document.getElementById('total_individuel')?.value || 0);

    Object.entries(pts_par_etudiant).forEach(([id_etu, nbpts]) => {
        const totalCell = document.querySelector(`.total[data-id-etu='${id_etu}']`);
        const noteFinaleCell = document.querySelector(`.final-grade[data-id-etu='${id_etu}']`);
        
        if (!totalCell) return;

        const isGroupe = id_etu === "0";
        const max_pts = isGroupe ? total_groupe : total_individuel;
        const ptsLimite = Math.min(Number(nbpts), max_pts);

        totalCell.textContent = `${ptsLimite.toFixed(1)} / ${max_pts.toFixed(1)}`;

        // Note finale SEULEMENT pour étudiants
        if (noteFinaleCell && !isGroupe && max_pts > 0) {
            const noteSur20 = (ptsLimite / max_pts) * 20;
            noteFinaleCell.textContent = `${noteSur20.toFixed(2)} / 20`;
        }

        pts_par_etudiant[id_etu] = ptsLimite.toFixed(1);
    });

    // 6. ENVOI SERVEUR
    fetch('/update_grille', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            grille: grille_rempli,
            total_par_etudiant: pts_par_etudiant,
            num_evaluation: document.getElementById('num_evaluation').value,
            id_groupe: document.getElementById('id_groupe').value
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            console.log('Grille sauvegardée');
        } else {
            console.error('Erreur:', data.error);
            alert("Erreur serveur : " + data.error);
        }
    })
    .catch(error => {
        console.error('Fetch error:', error);
        alert('Erreur de connexion');
    });
});
