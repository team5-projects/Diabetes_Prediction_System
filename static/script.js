function togglePregnancies() {
	const gender = document.getElementById('gender').value;
	const pregGroup = document.getElementById('preg-group');
	const pregInput = document.getElementById('pregnancies');
	if (gender === 'Male') {
		pregGroup.style.display = 'none';
		if (pregInput) pregInput.value = '0';
	} else {
		pregGroup.style.display = 'block';
	}
}

window.addEventListener('DOMContentLoaded', function () {
	togglePregnancies();
	const genderEl = document.getElementById('gender');
	if (genderEl) genderEl.addEventListener('change', togglePregnancies);

	const form = document.getElementById('diabetes-form');
	if (form) {
		form.addEventListener('submit', function (e) {
			const required = ['glucose', 'bloodpressure', 'skinthickness', 'insulin', 'bmi', 'dpf', 'age'];
			for (let id of required) {
				const el = document.getElementById(id);
				if (!el || el.value.trim() === '') {
					e.preventDefault();
					alert('Please fill all required fields.');
					if (el) el.focus();
					return false;
				}
			}
		});
	}
});

