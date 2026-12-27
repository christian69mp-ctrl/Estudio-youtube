# Auditoría de marcas legibles · material de puerto de Alcasec 2

OCR a 1 fotograma por segundo, a 1920×1080 (el tamaño al que lo verá el espectador). «MARCA» = naviera o empresa conocida; «TEXTO» = otro texto legible, revisado a ojo.

## Decisión (27/12)
- **Excluidos enteros** (marca legible durante gran parte del clip, o detectada también a ojo):
  - CONT_CERCA_141044 (Maersk, Hamburg Süd);
  - CAMION_141045 (CMA CGM, ONE, Seaco);
  - PUERTO2_216619 (Hapag-Lloyd, CMA CGM);
  - BARCO_29021 (Arkas, CMA CGM);
  - PUERTO_N_23759 (Maersk, COSCO, Hamburg Süd);
  - PUERTO_N_24255 (Evergreen, ONE, y a ojo CMA CGM y APL);
  - PUERTO2_198982 (ONE);
  - fotos PUERTO_NOCHE_F_6849995 (Maersk, Hamburg Süd) y PUERTO_NOCHE_F_3021820 (Hamburg).
- **Tramos excluidos:**
  - BARCO_23544, CONT_CERCA_23544 y PUERTO_N_23544, s. 14-18 (Yang Ming); son el mismo vídeo descargado tres veces;
  - PUERTO2_56044, s. 7-12;
  - ESTIBADOR_23232, s. 9-17.
- **Revisión a ojo (27/12, 12:20):** el OCR NO detectó dos logos grandes y estilizados: «Hapag-Lloyd» y «HMM» en PUERTO_NOCHE_F_6670684, y «EVERGREEN» en PUERTO_NOCHE_F_7418239. Las dos se excluyen. Conclusión: el OCR solo sirve de primer filtro; todo plano de puerto se revisa a ojo a resolución completa antes de usarlo.
- **Lista para el montaje:** `excluir_marcas.json`. El renderizador no puede elegir esos clips ni esos tramos.
- **Limitación:** el OCR no lo detecta todo; en PUERTO_N_24255, por ejemplo, no leyó «CMA CGM», que sí se ve a ojo. Por eso, antes de entregar, se revisa a ojo la hoja de contactos de todos los planos de puerto del montaje final.
- **Cambios en la fase 3:**
  - plano 111: PUERTO_NOCHE_F_6849995 → PUERTO_N_380829;
  - plano 136: PUERTO_N_23759 → PUERTO_N_385123;
  - plano 147: BARCO_23544, solo s. 0-13.

| Archivo | Veredicto | Marcas (segundo · texto) | Otros textos |
|---|---|---|---|
| BARCELONA_16995.mp4 | revisar textos |  | 25s Ontimg |
| BARCELONA_214571.mp4 | limpio |  |  |
| BARCELONA_29224.mp4 | limpio |  |  |
| BARCELONA_3943.mp4 | revisar textos |  | 0s Bershka · 0s maremagnum · 1s Bershka · 2s Bershka · 3s Bershka · 3s maremag |
| BARCELONA_43898.mp4 | revisar textos |  | 29s pakuten |
| BARCELONA_58398.mp4 | limpio |  |  |
| BARCO_23544.mp4 | EXCLUIR tramos | 16s MING |  |
| BARCO_29021.mp4 | EXCLUIR tramos | 0s ONE · 0s ARKAS · 1s ONE · 1s MARKAS · 2s ONE · 3s ONE · 3s BARKAS · 4s ONE | 0s CMACGM · 0s CMACGM · 0s CMACGM · 0s KLIN · 0s CMACGM · 0s CMACGM |
| BARCO_32052.mp4 | limpio |  |  |
| CAMION_141045.mp4 | EXCLUIR tramos | 0s ONE · 0s CAI · 1s ONE · 2s ONE · 3s ONE · 4s ONE · 4s CAI · 5s ONE | 0s CMACGM · 0s CMACGM · 0s CMACGM · 0s KLIN · 0s CMACGM · 0s opdr.com |
| CAMION_145455.mp4 | limpio |  |  |
| CAMION_98445.mp4 | limpio |  |  |
| CONT_CERCA_141044.mp4 | EXCLUIR tramos | 0s ONE · 0s CMAERSK · 0s DMAERSK · 0s DMAERSK · 0s MAERSK · 0s MAERSK · 0s ONE · 0s MAERSK | 0s MAERS · 0s MAERS · 0s AERSN · 0s ERSK · 0s AERS · 1s MAERSY |
| CONT_CERCA_141056.mp4 | revisar textos |  | 1s ZN · 5s 8521759 · 7s 5521759 · 7s EITL8064822 · 7s 1551 · 11s EG 979100] |
| CONT_CERCA_23544.mp4 | EXCLUIR tramos | 16s MING |  |
| ESTIBADOR_23232.mp4 | EXCLUIR tramos | 10s MAERSK · 16s DMAERSK | 10s Lantau |
| ESTIBADOR_237249.mp4 | limpio |  |  |
| ESTIBADOR_323513.mp4 | limpio |  |  |
| GRUAS_AMANECER_129250.mp4 | revisar textos |  | 0s DRA · 7s port · 8s port · 10s SORAYA · 11s SORAYA · 12s SORAYA |
| GRUAS_AMANECER_360536.mp4 | limpio |  |  |
| GRUAS_AMANECER_360823.mp4 | limpio |  |  |
| LANCHA_274001.mp4 | limpio |  |  |
| LANCHA_2946.mp4 | limpio |  |  |
| LANCHA_357752.mp4 | limpio |  |  |
| PUERTO2_141462.mp4 | revisar textos |  | 1s ZN · 5s 8521759 · 7s 5521759 · 7s EITL8064822 · 7s 1551 · 11s EG 979100] |
| PUERTO2_198982.mp4 | EXCLUIR tramos | 0s ONE · 1s ONE · 2s ONE · 3s ONE · 4s ONE · 6s ONE · 7s ONE · 8s ONE |  |
| PUERTO2_203623.mp4 | limpio |  |  |
| PUERTO2_216314.mp4 | limpio |  |  |
| PUERTO2_216619.mp4 | EXCLUIR tramos | 0s EHapagLoyd · 0s Hapag-Lloyd · 1s Hapag-Lloyd · 2s Hapag-Lloyd · 3s Hapag-Lloyd · 4s Hapag-Lloyd · 5s ONE · 5s Hapag-Lloyd | 1s EKpagLoyd · 7s BNE · 8s HapogUoyd · 10s CEHupagUoyd · 12s DNE · 12s HepagUoyd |
| PUERTO2_218920.mp4 | revisar textos |  | 0s HOMI · 0s 6811542 · 0s 45GL · 0s HONU · 0s 6811542 · 1s HOMI |
| PUERTO2_314643.mp4 | limpio |  |  |
| PUERTO2_327978.mp4 | limpio |  |  |
| PUERTO2_33014.mp4 | limpio |  |  |
| PUERTO2_47514.mp4 | limpio |  |  |
| PUERTO2_56044.mp4 | EXCLUIR tramos | 8s ONE · 9s ONE · 10s ONE · 11s ONE |  |
| PUERTO2_7328.mp4 | limpio |  |  |
| PUERTO_N_174459.mp4 | limpio |  |  |
| PUERTO_N_23544.mp4 | EXCLUIR tramos | 16s MING |  |
| PUERTO_N_23759.mp4 | EXCLUIR tramos | 6s COSCO · 8s COSCO.SHIPPING · 9s COSCO,SHIPPING · 11s COSCO,SHIPPING · 12s COSCO,SHIPPING · 13s COSCO SHIPPING · 13s TYANGMING · 14s COSCO,SHIPPING | 0s SHIPPING · 1s SHIPPING · 5s HIT · 6s ,SHIPPING · 6s HIT · 6s CMACM |
| PUERTO_N_24255.mp4 | EXCLUIR tramos | 7s EVERGREEN · 8s EVERGREEN · 9s EVERGREEN · 9s ONE · 11s EVERGREEN · 12s EVERGREEN · 13s EVERGREEN | 7s HIT · 7s NOKOR · 8s HIT · 9s HIT · 10s VERGREEN · 11s HT |
| PUERTO_N_364323.mp4 | limpio |  |  |
| PUERTO_N_380829.mp4 | limpio |  |  |
| PUERTO_N_385123.mp4 | limpio |  |  |
| BCN_PUERTO2_3891905.jpg | limpio |  |  |
| BCN_PUERTO2_4881008.jpg | limpio |  |  |
| BCN_PUERTO2_7099376.jpg | limpio |  |  |
| BCN_PUERTO2_756570.jpg | limpio |  |  |
| BCN_PUERTO2_984035.jpg | limpio |  |  |
| BCN_PUERTO_2197678.jpg | limpio |  |  |
| BCN_PUERTO_2251323.jpg | limpio |  |  |
| BCN_PUERTO_3596502.jpg | limpio |  |  |
| BCN_PUERTO_7418239.jpg | revisar textos |  | 0s EVERGHE |
| BCN_PUERTO_8000071.jpg | limpio |  |  |
| PUERTO_NOCHE_F_3021820.jpg | EXCLUIR tramos | 0s HAMBURG | 0s HHILA · 0s CHARDKA · 0s HOUSTON EXPRESS |
| PUERTO_NOCHE_F_3541607.jpg | limpio |  |  |
| PUERTO_NOCHE_F_6670684.jpg | revisar textos |  | 0s TERMINALBURCHARDKAI · 0s HMM STOCKHOLM · 0s PANAMA · 0s IMO9860352 |
| PUERTO_NOCHE_F_6849995.jpg | EXCLUIR tramos | 0s MAERSK · 0s HAMBURG SOD | 0s ERS · 0s ZIMEUROPE · 0s MONROVIA |
| PUERTO_NOCHE_F_7418239.jpg | revisar textos |  | 0s EVERGHE |
