document.addEventListener('DOMContentLoaded', function() {
    const competenceSelect = document.getElementById('combo_box_competences');
    const acsSelect = document.getElementById('acs_associe');

    const promoCible = document.getElementById('promo-cible').value;
    
    const tousLesAcsData = document.getElementById('acs-data');
    if (!tousLesAcsData) {
        console.error('Element acs-data not found');
        return;
    }
    


    const tousLesAcs = JSON.parse(tousLesAcsData.textContent);
    
    function filtrerAcs() {
        const competenceSelectionnee = competenceSelect.value;
        
        acsSelect.innerHTML = '<option value="">Sélectionnez un ACS</option>';
        
        const acsFiltres = tousLesAcs.filter(acs => acs.competence_id === competenceSelectionnee && acs.id.length > 3 && acs.id[2] === promoCible);
        
        acsFiltres.forEach(acs => {
            const option = document.createElement('option');
            option.value = acs.id;
            option.textContent = acs.nom;
            acsSelect.appendChild(option);
        });
        
        if (acsFiltres.length === 0 && competenceSelectionnee) {
            const option = document.createElement('option');
            option.value = "";
            option.textContent = "Aucun ACS disponible pour cette compétence";
            acsSelect.appendChild(option);
        }
    }

    if (competenceSelect) {
        competenceSelect.addEventListener('change', filtrerAcs);
        
        if (competenceSelect.value) {
            filtrerAcs();
        }
    }
});