

allInputs = document.querySelectorAll('input[type="number"]');

for (input of allInputs){
    input.addEventListener('change', function(e){ updateGrilleJS(e)});
}


function updateGrilleJS(e) {
        e.preventDefault();
        // Récupérer toutes les entrées de notes
        const grille_rempli = {
            'criteres': [],
            'livrables': [],
            'bonus': [],
            'github': {}
        };
        const pts_par_etudiant = {};

        // querySelectorAll => selecteur comme en css
        const critere_row = document.querySelectorAll('.critere-row');
        if (critere_row){
        critere_row.forEach(element => {
            const inputs = element.querySelectorAll('input');
            inputs.forEach(input => {
                const id_critere = input.getAttribute('data-id-critere');
                const id_etu = input.getAttribute('data-id-etu');
                const note = Number(input.value);
                grille_rempli['criteres'].push({
                    'id_critere': id_critere,
                    'id_etu': id_etu,
                    'note': note
                });
                pts_par_etudiant[id_etu] = (pts_par_etudiant[id_etu] || 0) + note;

            });
        });
        }

        const livrable_row = document.querySelectorAll('.livrable-row')
        if (livrable_row){
        livrable_row.forEach(element => {
            const inputs = element.querySelectorAll('input');
            inputs.forEach(input => {
                const id_livrable = input.getAttribute('data-id-livrable');
                const id_etu = input.getAttribute('data-id-etu');
                const note = Number(input.value);
                grille_rempli['livrables'].push({
                    'id_livrable': id_livrable,
                    'id_etu': id_etu,
                    'note': note
                });
                pts_par_etudiant[id_etu] = (pts_par_etudiant[id_etu] || 0) + note;

            });
        });
        }

        const bonus_row = document.querySelectorAll('.bonus-row');
        if (bonus_row){
        bonus_row.forEach(element => {
            const inputs = element.querySelectorAll('input');
            inputs.forEach(input => {
                const id_bonus = input.getAttribute('data-id-bonus');
                const id_etu = input.getAttribute('data-id-etu');
                const note = Number(input.value);
                grille_rempli['bonus'].push({
                    'id_bonus': id_bonus,
                    'id_etu': id_etu,
                    'note': note
                });
                pts_par_etudiant[id_etu] = (pts_par_etudiant[id_etu] || 0) + note;
            });
        });
        const git = document.querySelector('.git');
        if (git) {
            const id_etu = git.getAttribute('data-id-etu');
            const note = Number(git.value);
            grille_rempli['github'] = {
                id_etu : note
            };
            pts_par_etudiant[id_etu] = (pts_par_etudiant[id_etu] || 0) + note;
        }
        }


        // object entries permet un parcour des objet comme en python (enfin je crois...)
        Object.entries(pts_par_etudiant).forEach(([id_etu, nbpts]) => {
            console.log(id_etu);
            // permet de selectionner un element avec data-... =
            const total = document.querySelector(`.total[data-id-etu='${id_etu}']`);
            const note_finale = document.querySelector(`.final-grade[data-id-etu='${id_etu}']`);
            const max_pts = Number(document.getElementById('total_individuel').value);
            if (max_pts - nbpts < 0){
                nbpts = max_pts;
            }
            total.textContent = String(nbpts.toFixed(2)) + " / " + String(max_pts.toFixed(2));
            // toFixed(2) pour arrondir à 2 décimales
            note_finale.textContent = total_sur_20(nbpts, max_pts).toFixed(2) + " / 20";
            pts_par_etudiant[id_etu] = nbpts.toFixed(2);
        });


        // -----------------------------------------
        // Code Générer avec l'aide de ChatGPT
        // -----------------------------------------
        fetch('/update_grille', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            grille: grille_rempli,
            total_par_etudiant: pts_par_etudiant,
            num_evaluation: document.getElementById('num_evaluation').value
            })
        })
        .then(response => response.json())
        .then(data => {
            if(data.success){
                // alert('Données enregistrées avec succès !');
            } else {
                console.error(data.error);
                    alert("Erreur serveur : " + data.error);
            }
        })
        .catch(error => console.error('Fetch error:', error));

        };





    function total_sur_20(nb_pts, total_pts) {
        return (nb_pts / total_pts) * 20;
    }