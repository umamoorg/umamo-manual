// The version and language menus of the published manual.
// publish/build_site.py writes them into every page.  Each option's value is
// the address to go to, so all this script does is go there.
(function () {
	"use strict";
	document.addEventListener("change", function (event) {
		var select = event.target;

		if (!(select instanceof HTMLSelectElement) || !select.hasAttribute("data-umamo-switch")) {
			return;
		}

		var option = select.options[select.selectedIndex];

		if (!option) {
			return;
		}

		var language = option.getAttribute("data-lang");

		if (language) {
			try {
				//The root of the site opens this language next time.
				localStorage.setItem("umamo-language", language);
			} catch (error) {
				//Storage can be turned off.
			}
		}

		var target = new URL(option.value, location.href);

		if (option.hasAttribute("data-same-page")) {
			//Keep the place on the page, and the query of the search page.
			target.search = location.search;
			target.hash = location.hash;
		}

		location.assign(target.href);
	});
})();
