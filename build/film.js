/* r23 (site owner): the 30-second overview film is the original one (the engine's FILMS.overview), refined in place.
   This file is injected into site.js by content.js() after FILMS and before mountFilm. */
/* the film's fonts load before its first frame, so no scene is drawn in a fallback face */
if(document.fonts&&document.fonts.load)['500 12px "IBM Plex Mono"','600 12px Poppins','700 12px Poppins'].forEach(f=>document.fonts.load(f).catch(()=>{}));
