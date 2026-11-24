/* story order: the storm, how we got here, the drivers, the risks, the forecast, and the close-out */
(function () {
  const IDS = [0, 1, 14, 21, 29, 22, 8, 16, 30, 31, 2, 27, 28, 19, 32, 25, 20, 26], MINS = [.5, 1, 1, 1.25, 1, 1.25, .75, 1.5, 1.25, 1.5, 1, .75, .75, 1, 1, 1.5, 1.5, 1];
  const picked = IDS.map((i, j) => { const d = SL[i]; d.min = MINS[j]; return d; }); SL.length = 0; picked.forEach(d => SL.push(d));
})();
