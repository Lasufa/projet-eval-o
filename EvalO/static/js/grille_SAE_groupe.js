
allInputs = document.querySelectorAll('input[type="number"]');


for (input of allInputs){
    input.addEventListener('change', function(e){ updateGrilleJS(e)});
}
    
    
function updateGrilleJS(e) {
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

    // 4. GITHUB (ne PAS ajouter aux totaux, juste stocker)
    const git_inputs = document.querySelectorAll('.git');
    git_inputs.forEach(input => {
        const id_etu = input.getAttribute('data-id-etu');
        const note = Number(input.value) || 0;
        grille_rempli['github'][id_etu] = note;
        // NE PAS ajouter aux points : les commits servent uniquement à ajuster la note finale
    });

    // 5. CALCUL ET AFFICHAGE DES TOTAUX
    const total_groupe = Number(document.getElementById('total_groupe')?.value || 0);
    const total_individuel = Number(document.getElementById('total_individuel')?.value || 0);

    // Calculer le total des commits du groupe et la moyenne
    const total_commits_groupe = Number(grille_rempli['github']['0'] || 0);
    
    // Compter le nombre d'étudiants (tous les id_etu sauf "0")
    const etudiants_ids = Object.keys(pts_par_etudiant).filter(id => id !== "0");
    const nb_etudiants = etudiants_ids.length;
    const moyenne_commits = nb_etudiants > 0 && total_commits_groupe > 0 
        ? total_commits_groupe / nb_etudiants 
        : 0;

    // Note de groupe brute
    const note_groupe_brute = pts_par_etudiant["0"] || 0;
    const note_groupe_sur_20 = total_groupe > 0 ? (note_groupe_brute / total_groupe) * 20 : 0;

    Object.entries(pts_par_etudiant).forEach(([id_etu, nbpts]) => {
        const totalCell = document.querySelector(`.total[data-id-etu='${id_etu}']`);
        const noteFinaleCell = document.querySelector(`.final-grade[data-id-etu='${id_etu}']`);
        
        if (!totalCell) return;

        const isGroupe = id_etu === "0";
        const max_pts = isGroupe ? total_groupe : total_individuel;
        const ptsLimite = Math.min(Number(nbpts), max_pts);

        totalCell.textContent = `${ptsLimite.toFixed(1)} / ${max_pts.toFixed(1)}`;

        if (noteFinaleCell) {
            if (isGroupe) {
                // Note finale du groupe (simple)
                if (max_pts > 0) {
                    noteFinaleCell.textContent = `${note_groupe_sur_20.toFixed(2)} / 20`;
                }
            } else {
                // Note finale de l'étudiant avec ajustement commits
                if (max_pts > 0) {
                    const nb_commits_etudiant = Number(grille_rempli['github'][id_etu] || 0);
                    let note_finale_etudiant;

                    // Appliquer la formule de l'image
                    if (moyenne_commits > 0) {
                        const proportion = nb_commits_etudiant / moyenne_commits;
                        
                        if (proportion >= 1) {
                            // Si >= moyenne : note_groupe
                            note_finale_etudiant = note_groupe_sur_20;
                        } else {
                            // Si < moyenne : note_groupe * proportion
                            note_finale_etudiant = note_groupe_sur_20 * proportion;
                        }
                    } else {
                        // Pas de commits : note groupe brute
                        note_finale_etudiant = note_groupe_sur_20;
                    }

                    noteFinaleCell.textContent = `${note_finale_etudiant.toFixed(2)} / 20`;
                }
            }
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
};