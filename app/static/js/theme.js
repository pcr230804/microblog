// Toggle de tema claro/escuro — JS puro, sem dependências.
// O tema inicial é aplicado por um script inline no <head> (evita flash);
// aqui só ligamos o botão e persistimos a escolha.
document.addEventListener("DOMContentLoaded", function () {
	const toggle = document.getElementById("theme-toggle");
	if (!toggle) {
		return;
	}
	toggle.addEventListener("click", function () {
		const root = document.documentElement;
		const next =
			root.getAttribute("data-bs-theme") === "dark" ? "light" : "dark";
		root.setAttribute("data-bs-theme", next);
		localStorage.setItem("theme", next);
	});
});
