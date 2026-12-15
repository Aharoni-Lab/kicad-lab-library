# Third-Party Notices

This repository includes material from the following third-party sources.

## Espressif KiCad Library

Included material:

- The `ESP32-P4X` symbol in `symbols/AharoniLab_MCU.kicad_sym`
- `footprints/AharoniLab_Package_DFN_QFN.pretty/ESP32-P4.kicad_mod`

Source: <https://github.com/espressif/kicad-libraries>
Upstream revision: `dd76561`
License: Creative Commons Attribution-ShareAlike 4.0 International, with the
KiCad library design exception described in the upstream `LICENSE.md`.

Modifications: extracted the ESP32-P4X symbol and shared ESP32-P4 footprint
into Aharoni Lab library categories; updated the footprint library reference,
KiCad format metadata, validation metadata, and source attribution.

## SnapMagic ESP32-P4 3D Model

Included material:

- `3dmodels/AharoniLab_Package_DFN_QFN.3dshapes/ESP32-P4.step`

Source: <https://www.snapeda.com/parts/ESP32-P4NRW16/Espressif%20Systems/view-part/>
Original download: `ESP32-P4NRW16--3DModel-STEP-510211.STEP`
Original model title: `ESP32-P4NRW32.STEP`
SHA-256 after line-ending normalization: `8f2f73a16d7b0102adb99f68953d98fea7fcd68d85b1f989f208c0dadcfbe0ab`
License: Creative Commons Attribution-ShareAlike 4.0 International, with
SnapMagic Design Exception 1.0.

Modifications: renamed the file to `ESP32-P4.step` and linked it to the
ESP32-P4 footprint with a -90-degree X rotation. The STEP geometry itself is
unchanged.

## KiCad Official Libraries

Included material:

- The `TLV62568DBV`, `TLV62569DBV`, and `TLV62569DDC` symbols in
  `symbols/AharoniLab_Power.kicad_sym` (from `Regulator_Switching`)
- `footprints/AharoniLab_Package_SOT.pretty/SOT-23-5.kicad_mod`
  (from `Package_TO_SOT_SMD.pretty`)
- `footprints/AharoniLab_Package_SOT.pretty/SOT-23-6.kicad_mod`: pad, fab, and
  courtyard geometry reproduced from `Package_TO_SOT_SMD.pretty/SOT-23-6.kicad_mod`
  (silkscreen and metadata redrawn)
- `3dmodels/AharoniLab_Package_SOT.3dshapes/SOT-23-5.step` and `SOT-23-6.step`
  (from `Package_TO_SOT_SMD.3dshapes`)
- The `TestPoint` symbol in `symbols/AharoniLab_Connector.kicad_sym`
  (from `Connector`)
- `3dmodels/AharoniLab_Inductor_SMD.3dshapes/L_Murata_DFE201610P.step`
  (from `Inductor_SMD.3dshapes`), used as a same-size stand-in model for the
  TDK `L_TDK_TFM201610ALMA` footprint
- The `W25Q128JVSIQ` symbol in `symbols/AharoniLab_Memory.kicad_sym`
  (from `Memory_Flash`: `W25Q128JVS`, derived upstream from `W25Q32JVSS`)
- The `Crystal_GND24` symbol in `symbols/AharoniLab_Passive.kicad_sym`
  (from `Device`)
- `footprints/AharoniLab_Package_SO.pretty/SOIC-8_5.3x5.3mm_P1.27mm.kicad_mod`
  and `3dmodels/AharoniLab_Package_SO.3dshapes/SOIC-8_5.3x5.3mm_P1.27mm.step`
  (from `Package_SO`)
- `footprints/AharoniLab_Crystal.pretty/Crystal_SMD_3225-4Pin_3.2x2.5mm.kicad_mod`
  and `3dmodels/AharoniLab_Crystal.3dshapes/Crystal_SMD_3225-4Pin_3.2x2.5mm.step`
  (from `Crystal`)
- Symbol graphics of `61201221621`, `FTSH-106-01-L-DV` and `B3B-PH-K-S` in
  `symbols/AharoniLab_Connector.kicad_sym` (from `Connector_Generic`:
  `Conn_02x06_Odd_Even` and `Conn_01x03`)
- `footprints/AharoniLab_Connector.pretty/JST_PH_B3B-PH-K_1x03_P2.00mm_Vertical.kicad_mod`
  and its STEP model (from `Connector_JST`)
- `footprints/AharoniLab_Connector.pretty/Wuerth_WR-BHD_61201221621_2x06_P2.54mm_Vertical.kicad_mod`:
  geometry derived from `Connector_IDC.pretty/IDC-Header_2x06_P2.54mm_Vertical.kicad_mod`;
  `3dmodels/AharoniLab_Connector.3dshapes/IDC-Header_2x06_P2.54mm_Vertical.step`
  (from `Connector_IDC.3dshapes`)
- `3dmodels/AharoniLab_Connector.3dshapes/PinHeader_2x06_P1.27mm_Vertical_SMD.step`
  (from `Connector_PinHeader_1.27mm.3dshapes`), stand-in model for the Samtec
  FTSH-106 footprints
- `footprints/AharoniLab_LED_SMD.pretty/LED_0805_2012Metric.kicad_mod` and its
  STEP model (from `LED_SMD`)
- Symbol graphics and pin layout of `TMP117AIDRVR` in
  `symbols/AharoniLab_Sensor.kicad_sym` (from `Sensor_Temperature`:
  `TMP117xxDRV`, derived upstream from `TMP102xxDRL`)
- `3dmodels/AharoniLab_Package_DFN_QFN.3dshapes/WSON-6-1EP_2x2mm_P0.65mm_EP1x1.6mm.step`
  (from `Package_SON.3dshapes`), linked to the lab-drawn `Texas_DRV0006A_*`
  footprints
- The `AS7341-DLGM` symbol in `symbols/AharoniLab_Sensor.kicad_sym` (from
  `Sensor_Optical`: `AS7341DLG`) and
  `footprints/AharoniLab_Package_DFN_QFN.pretty/AMS_OLGA-8_2x3.1mm_P0.8mm.kicad_mod`
  (from `Package_LGA`; no upstream STEP model exists)
- The `MCP4728T-E_UN` symbol in `symbols/AharoniLab_Misc.kicad_sym`
  (from `Analog_DAC`: `MCP4728`)
- Symbol graphics and pin layout of `TLV4333IPWR` in
  `symbols/AharoniLab_OpAmp.kicad_sym` (from `Amplifier_Operational`: `LM2902`,
  which carries the same quad op-amp pinout)
- The `DMN2056U-7` and `DMN2004DWK-7` symbols in
  `symbols/AharoniLab_Transistor.kicad_sym` (from `Transistor_FET`:
  `Q_NMOS_GSD` and `Q_Dual_NMOS_S1G1D2S2G2D1`)
- The `SN74LVC2G04DBVR` symbol in `symbols/AharoniLab_Logic.kicad_sym`
  (from `74xGxx`: `74LVC2G04`)
- Symbol graphics and pin layout of `TMUX1308PWR` in
  `symbols/AharoniLab_Misc.kicad_sym` (from `Analog_Switch`: `TMUX4051PW`,
  which carries the same TSSOP-16 pinout)
- `footprints/AharoniLab_Package_SO.pretty/MSOP-10_3x3mm_P0.5mm.kicad_mod`,
  `TSSOP-14_4.4x5mm_P0.65mm.kicad_mod` and `TSSOP-16_4.4x5mm_P0.65mm.kicad_mod`
  with their STEP models (from `Package_SO`)
- `footprints/AharoniLab_Package_SOT.pretty/SOT-23.kicad_mod` and its STEP model
  (from `Package_TO_SOT_SMD`)
- `footprints/AharoniLab_Resistor_SMD.pretty/R_1206_3216Metric_N.kicad_mod` and
  `3dmodels/AharoniLab_Resistor_SMD.3dshapes/R_1206_3216Metric.step`
  (from `Resistor_SMD`)
- Silkscreen and courtyard geometry of
  `footprints/AharoniLab_LED_SMD.pretty/LED_PLCC-2_3.5x2.8mm_Nested2214_KA.kicad_mod`
  (from `LED_SMD`: `LED_PLCC-2_3.4x3.0mm_AK`); its land pattern is lab-drawn
  from the Wuerth and ams-OSRAM drawings and no upstream STEP model exists
- Symbol graphics and pin layout of `OPA2320AIDR` in
  `symbols/AharoniLab_OpAmp.kicad_sym` (from `Amplifier_Operational`: `OPA2325`,
  which carries the same dual op-amp pinout)
- Symbol graphics and pin layout of `TLV3201AIDBVR` in
  `symbols/AharoniLab_OpAmp.kicad_sym` (from `Comparator`: `MCP6561-OT`, which
  carries the same SOT-23-5 pinout)
- Symbol graphics and pin layout of `ADS1115IDGSR` in
  `symbols/AharoniLab_Misc.kicad_sym` (from `Analog_ADC`: `ADS1015IDGS`, which
  upstream `ADS1115IDGS` extends)
- The `D_Photo` symbol in `symbols/AharoniLab_Passive.kicad_sym` (from `Device`)
- `footprints/AharoniLab_Package_SO.pretty/SOIC-8_3.9x4.9mm_P1.27mm.kicad_mod`
  and its STEP model (from `Package_SO`)
- The `DRV8833PWPR` symbol in `symbols/AharoniLab_Power.kicad_sym`
  (from `Driver_Motor`: `DRV8833PWP`)
- `footprints/AharoniLab_Package_SO.pretty/HTSSOP-16-1EP_4.4x5mm_P0.65mm_EP3.4x5mm_Mask2.46x2.31mm.kicad_mod`
  (from `Package_SO`), together with the `HTSSOP-16-1EP_4.4x5mm_P0.65mm_EP3.4x5mm`
  STEP model (the mask variant has no separate upstream model)
- Symbol graphics and contact tabs of `BM07B-SRSS-TB` in
  `symbols/AharoniLab_Connector.kicad_sym` (from `Connector_Generic`: `Conn_01x07`)
- `footprints/AharoniLab_Connector.pretty/JST_SH_BM07B-SRSS-TB_1x07-2MP_P1.00mm_Vertical.kicad_mod`
  and its STEP model (from `Connector_JST`: `JST_SH_BM07B-SRSS-TB_1x07-1MP_P1.00mm_Vertical`)
- `footprints/AharoniLab_Diode_SMD.pretty/D_SOD-123.kicad_mod` and its STEP
- `footprints/AharoniLab_Diode_SMD.pretty/D_SOD-123F.kicad_mod` and `3dmodels/AharoniLab_Diode_SMD.3dshapes/D_SOD-123F.step` (from `Diode_SMD.pretty` / `Diode_SMD.3dshapes`; metadata properties added, description and tags reworded)
  model (from `Diode_SMD`)

Sources: <https://gitlab.com/kicad/libraries/kicad-symbols> (revision `b705e03a`),
<https://gitlab.com/kicad/libraries/kicad-footprints> (revision `c2593cf2`),
<https://gitlab.com/kicad/libraries/kicad-packages3D> (revision `e62ed1fc`).
SHA-256 after line-ending normalization:
`SOT-23-5.step` `720a6eab0024069bbee68e7cb4c3ff1149468a34611225cdc852662c5d0ec2b7`,
`SOT-23-6.step` `c9fe686b4d1b56927a41fa84a9bc1efb61d8a45a123a3db43bcaa05c2891d635`,
`L_Murata_DFE201610P.step` `0829341686f236e20609ac5135af9e13e03950a3b8eacf3588f502bb45483e97`,
`SOIC-8_5.3x5.3mm_P1.27mm.step` `121aee742692bb7bc9ef49972786ecb89d1b2d62ab089ed278651a884c800331`,
`Crystal_SMD_3225-4Pin_3.2x2.5mm.step` `d2a89df82ee5f0f56ef23ee59c8161b8d4e92af2b21959d72778316dde3f9f22`,
`IDC-Header_2x06_P2.54mm_Vertical.step` `22db52d400c42c3f1f280f407cfa3b928f5cee52d32e0c24e4ce2542c7fb8bc7`,
`JST_PH_B3B-PH-K_1x03_P2.00mm_Vertical.step` `00cbe1522070150893f96728ffaa78070972f025d63c45f899e18b3060a41f2d`,
`PinHeader_2x06_P1.27mm_Vertical_SMD.step` `dfbdf4cac7fb2444a0fee0da9561e052e641708453d0fad0c510694f3ad40b05`,
`LED_0805_2012Metric.step` `0aa8b791804f5d72a2fc7d1bf231dd9959207d83df8ad801176fbc459f575b98`,
`WSON-6-1EP_2x2mm_P0.65mm_EP1x1.6mm.step` `a159a524ab16d3406353a16f8c20b59f5679eea26e2d41174628288b5b9da702`,
`MSOP-10_3x3mm_P0.5mm.step` `b8f88eac3ce221c2ccb0b5048f9ad49c2ef4af148f8ae50c4e232e357683f547`,
`TSSOP-14_4.4x5mm_P0.65mm.step` `3ee5786aae56190997aa793ba3cfc003fd616782770e29719b4562f012982245`,
`TSSOP-16_4.4x5mm_P0.65mm.step` `6ad5e98224d02a427d9a6b929a28dbc158b9925fba5adec12db05079f1016948`,
`SOT-23.step` `dd5d1711204e1d8d26cd11490923bd84340820baa69538c385a4300ec2539bc0`,
`R_1206_3216Metric.step` `f5d1ea5c47935091292bd1c6c698e0df88d3d4bbf92bf66b4c97e49df5be9ebc`,
`SOIC-8_3.9x4.9mm_P1.27mm.step` `07f46cff378d30e6c27dfd5a03092c795323f86d91c71fc7e743f4f418dc553a`,
`HTSSOP-16-1EP_4.4x5mm_P0.65mm_EP3.4x5mm_Mask2.46x2.31mm.step`
`162c198aebee57d60d962a52091321dc07d3f4e6e991d64310c77e10a802cf8f`,
`JST_SH_BM07B-SRSS-TB_1x07-2MP_P1.00mm_Vertical.step`
`7df6eb693edebff163e7f953295508a8dc894e09fba0d898788e96be8c7b0dd8`,
`D_SOD-123.step` `b3dc4065573abc72e3d5b4cca0e908f72a24205a41b6284b1f75ccacbe99adf8`.
License: Creative Commons Attribution-ShareAlike 4.0 International, with the
KiCad Libraries License exception (<https://www.kicad.org/libraries/license/>).

Modifications: flattened the `TLV62569*`, `W25Q128JVS` and `TMP117xxDRV` symbols, which
upstream derives via `extends`, into complete symbols; added lab validation and
provenance properties; repointed footprint and 3D model references to the
AharoniLab libraries; removed the upstream `KiLib_Generator` property; switched
datasheet links to HTTPS; added lab properties and a default AharoniLab
footprint to the `TestPoint` symbol; moved the box-header polarization notch
to the even-pin row and set 1.1 mm holes per the Wuerth drawing; reused the
`LM2902`, `Q_NMOS_GSD`, `Q_Dual_NMOS_S1G1D2S2G2D1` and `TMUX4051PW` drawings for
the pin-compatible parts named above, retyped the MCP4728 `RDY/BSY` pin as
open-collector, renamed its `VOUTx` pins to `OUTx`, widened its pin-name offset
to 20 mils (also on the quad op-amp) and retyped the TMUX1308 pin 7 as a hidden
no-connect; reused the `OPA2325`, `MCP6561-OT` and `ADS1015IDGS` drawings for
the pin-compatible parts named above, renamed the comparator's `V-` pin to
`GND`, retyped the ADS1115 `ALERT/RDY` pin as open-collector, widened both new
analog symbols' pin-name offsets to 20 mils, and split a retraced polyline in
the `D_Photo` arrow so it passes the KLC geometry check; on the DRV8833
un-hid the PowerPAD pin, moved it off the `GND` pin, renamed it `PPAD` and
retyped `VINT` as a power output; added two mounting-tab pins (`MP1`, `MP2`) to
the `Conn_01x07` drawing for the JST header and renumbered that footprint's two
solder-tab pads from `MP`/`MP` to `MP1`/`MP2`; renamed the two STEP models above
to match their footprint names. STEP geometry is unchanged.

## SnapMagic USB4105-GF-A-120 3D Model

Included material:

- `3dmodels/AharoniLab_Connector.3dshapes/USB4105-GF-A-120.step`

Source: <https://www.snapeda.com/parts/USB4105-GF-A-120/Global+Connector+Technology/view-part/>
Original download: `USB4105-GF-A-120--3DModel-STEP-56544.STEP` (byte-identical to
`USB4105-GF-A-120.step` inside `USB4105-GF-A-120.zip`)
Original model title: `USB4105-GF-A-120.STEP`
SHA-256 after line-ending normalization: `bbfaec895482fcd791d00205404932dd262c6f9e28186767ca85987841c2a718`
License: Creative Commons Attribution-ShareAlike 4.0 International, with
SnapMagic Design Exception 1.0.

Modifications: renamed the file to `USB4105-GF-A-120.step` and linked it to the
`GCT_USB4105-GF-A-120` footprint with a -90-degree X rotation and a 1.1 mm Y
offset. The STEP geometry itself is unchanged. The footprint's pad geometry
follows the SnapEDA footprint from the same download, which matches the GCT
recommended PCB layout; the schematic symbol was redrawn from the GCT datasheet.

## Texas Instruments 3D Models

Included material (TI package models, obtained through Ultra Librarian downloads;
geometry unchanged, each linked to its footprint with a -90-degree X rotation;
TI design-resource terms permit use in designs built around the TI part):

- `3dmodels/AharoniLab_Package_DFN_QFN.3dshapes/DPY0002A.stp`: TI model `DPY0002A_ASM` (X1SON-2, Creo, 2018-09-20), from `ul_TPD1E10B06DPYR.zip`; SHA-256 after line-ending normalization `16f57d9cdb3d67d3c0533ba7742feefd12568538ce331a61799e4f38dabc0ea0`.
- `3dmodels/AharoniLab_Package_DFN_QFN.3dshapes/RUX0012A.stp`: TI model `RUX0012A_ASM` (VQFN-HR-12, Creo, 2018-10-04), from `ul_TPS2121RUXR.zip`; SHA-256 after line-ending normalization `07757e0861b58b27cbcba8e95c9c0f4f5828c1419abbfa2450bebbb7804ad91b`.
- `3dmodels/AharoniLab_Package_DFN_QFN.3dshapes/RVK0012A.stp`: TI model `RVK0012A_ASM` (WQFN-12 with exposed pad, Creo, 2021-10-11), from `ul_TLV3605RVKR.zip`; SHA-256 after line-ending normalization `52df539e29ec317cc117d5940743e58dec74da85c38eebf6a685fa48472cbc50`.

## KiCad Official Libraries (Button_Switch_SMD)

Included material:

- `footprints/AharoniLab_Switch_SMD.pretty/SW_SPST_PTS810.kicad_mod`
- `3dmodels/AharoniLab_Switch_SMD.3dshapes/SW_SPST_PTS810.step`

Source: KiCad official footprint library `Button_Switch_SMD` and 3D library `Button_Switch_SMD.3dshapes` (KiCad 10.0).
License: Creative Commons Attribution-ShareAlike 4.0 International, with the KiCad library design exception.

Modifications: removed UUIDs, added `Validated`, `Contributor` and `Source` properties, repointed the 3D model path to `${AHARONI_LAB_KICAD_LIB}`.

## KiCad Official Libraries (Package_SON)

Included material:

- `footprints/AharoniLab_Package_DFN_QFN.pretty/Texas_R-PUSON-N14.kicad_mod`
- `3dmodels/AharoniLab_Package_DFN_QFN.3dshapes/Texas_R-PUSON-N14.step`

Source: KiCad official footprint library `Package_SON` and 3D library `Package_SON.3dshapes` (KiCad 10.0.5).
License: Creative Commons Attribution-ShareAlike 4.0 International, with the KiCad library design exception.

Modifications: replaced the `KiLib_Generator` property with `Validated`, `Contributor` and `Source` properties, repointed the 3D model path to `${AHARONI_LAB_KICAD_LIB}`.

## KiCad Official Libraries (MountingHole)

Included material:

- `footprints/AharoniLab_Connector.pretty/MountingHole_2.2mm_M2_Pad_Via.kicad_mod`
- `footprints/AharoniLab_Connector.pretty/MountingHole_2.2mm_M2_Pad.kicad_mod`
- `footprints/AharoniLab_Connector.pretty/MountingHole_2.2mm_M2.kicad_mod`
- `footprints/AharoniLab_Connector.pretty/MountingHole_2.7mm_M2.5_Pad_Via.kicad_mod`
- `footprints/AharoniLab_Connector.pretty/MountingHole_2.7mm_M2.5_Pad.kicad_mod`
- `footprints/AharoniLab_Connector.pretty/MountingHole_2.7mm_M2.5.kicad_mod`

Source: KiCad official footprint library `MountingHole` (KiCad 10.0.5). The `MountingHole_Pad` and `MountingHole` schematic symbols are redrawn after KiCad's `Mechanical` symbol library.
License: Creative Commons Attribution-ShareAlike 4.0 International, with the KiCad library design exception.

Modifications: replaced the `KiLib_Generator` property with `Validated`, `Contributor` and `Source` properties.

## KiCad Official Libraries (chip passives, pin headers, solder jumpers)

Included material:

- `footprints/AharoniLab_Capacitor_SMD.pretty/C_0201_0603Metric_L.kicad_mod`
- `footprints/AharoniLab_Capacitor_SMD.pretty/C_0201_0603Metric_N.kicad_mod`
- `footprints/AharoniLab_Capacitor_SMD.pretty/C_0402_1005Metric_L.kicad_mod`
- `footprints/AharoniLab_Capacitor_SMD.pretty/C_0402_1005Metric_N.kicad_mod`
- `footprints/AharoniLab_Capacitor_SMD.pretty/C_0603_1608Metric_L.kicad_mod`
- `footprints/AharoniLab_Capacitor_SMD.pretty/C_0603_1608Metric_N.kicad_mod`
- `footprints/AharoniLab_Capacitor_SMD.pretty/C_0805_2012Metric_L.kicad_mod`
- `footprints/AharoniLab_Capacitor_SMD.pretty/C_0805_2012Metric_N.kicad_mod`
- `footprints/AharoniLab_Capacitor_SMD.pretty/C_1206_3216Metric_N.kicad_mod`
- `footprints/AharoniLab_Capacitor_SMD.pretty/C_1210_3225Metric_N.kicad_mod`
- `footprints/AharoniLab_Connector.pretty/PinHeader_1x02_P2.54mm_Vertical.kicad_mod`
- `footprints/AharoniLab_Connector.pretty/PinHeader_1x03_P2.54mm_Vertical.kicad_mod`
- `footprints/AharoniLab_Connector.pretty/PinHeader_1x04_P2.54mm_Vertical.kicad_mod`
- `footprints/AharoniLab_Connector.pretty/PinHeader_1x06_P2.54mm_Vertical.kicad_mod`
- `footprints/AharoniLab_Connector.pretty/SolderJumper-2_P1.3mm_Open_RoundedPad1.0x1.5mm.kicad_mod`
- `footprints/AharoniLab_Connector.pretty/SolderJumper-3_P1.3mm_Open_RoundedPad1.0x1.5mm.kicad_mod`
- `footprints/AharoniLab_Inductor_SMD.pretty/L_0201_0603Metric_L.kicad_mod`
- `footprints/AharoniLab_Inductor_SMD.pretty/L_0201_0603Metric_N.kicad_mod`
- `footprints/AharoniLab_Inductor_SMD.pretty/L_0402_1005Metric_L.kicad_mod`
- `footprints/AharoniLab_Inductor_SMD.pretty/L_0402_1005Metric_N.kicad_mod`
- `footprints/AharoniLab_Inductor_SMD.pretty/L_0603_1608Metric_L.kicad_mod`
- `footprints/AharoniLab_Inductor_SMD.pretty/L_0603_1608Metric_N.kicad_mod`
- `footprints/AharoniLab_Inductor_SMD.pretty/L_0805_2012Metric_L.kicad_mod`
- `footprints/AharoniLab_Inductor_SMD.pretty/L_0805_2012Metric_N.kicad_mod`
- `footprints/AharoniLab_Resistor_SMD.pretty/R_0201_0603Metric_L.kicad_mod`
- `footprints/AharoniLab_Resistor_SMD.pretty/R_0201_0603Metric_N.kicad_mod`
- `footprints/AharoniLab_Resistor_SMD.pretty/R_0402_1005Metric_L.kicad_mod`
- `footprints/AharoniLab_Resistor_SMD.pretty/R_0402_1005Metric_N.kicad_mod`
- `footprints/AharoniLab_Resistor_SMD.pretty/R_0603_1608Metric_L.kicad_mod`
- `footprints/AharoniLab_Resistor_SMD.pretty/R_0603_1608Metric_N.kicad_mod`
- `footprints/AharoniLab_Resistor_SMD.pretty/R_0805_2012Metric_L.kicad_mod`
- `footprints/AharoniLab_Resistor_SMD.pretty/R_0805_2012Metric_N.kicad_mod`

These footprints come from KiCad's `Capacitor_SMD`, `Inductor_SMD`, `Resistor_SMD`,
`Connector_PinHeader_2.54mm` and `Jumper` libraries. The `_N` and `_L`
variants are the lab's nominal and least density-level versions of the
corresponding KiCad chip footprints.

STEP models from the matching KiCad `.3dshapes` libraries, with SHA-256 of
each file after removing carriage returns:
`C_0201_0603Metric.step` `453afba1c6e8ad718c79c3b370606cdf345221d24ac8202778236e8b3bfb19c7`,
`C_0402_1005Metric.step` `03e44c4b2b727b8d4b6b1fd598cbd12dd5e614f1dfeefa96a92a07e3a3b312a2`,
`C_0603_1608Metric.step` `4857b3dc717675bf1fb22edda622ac3b3ae03cf44d81eefaf3fa3ba3a86d84c1`,
`C_0805_2012Metric.step` `9a669c1a2f1ea25b88b401acef6efeaa80a067bd7da9db6993de719a7fbe155c`,
`C_1206_3216Metric.step` `11e948c72c90e2b6322436b72745f40ff4e8ba0da64fb2a0df943dfa61e89c1a`,
`C_1210_3225Metric.step` `f8510481c5044113cf49b0fa6dd54ddab9224508bd6808e1afab8ef0cefdefc9`,
`PinHeader_1x02_P2.54mm_Vertical.step` `ea4d0799007ebdd3945072bf255d673d2fe87eb05fda85fd8d7993ad9397da41`,
`PinHeader_1x03_P2.54mm_Vertical.step` `b91b4ac5acf1a0d28a676703db972d17b8f11ef26a85b58d60786a69246b921b`,
`PinHeader_1x04_P2.54mm_Vertical.step` `a74079b8d06bda78847623b39ee1855ffd1d9a8c1e896b349e4f1dc2056d44d9`,
`PinHeader_1x06_P2.54mm_Vertical.step` `d6113af109a14a67c50dcefd1cfc7b43b59b59afa85d808b2319e2452da91318`,
`L_0201_0603Metric.step` `303a886d7d6d526df33deb11f533d5e25b0f1acdadadb70657d7df635d21352e`,
`L_0402_1005Metric.step` `8bf2ae2bbd9d8b716db21d8d7fb903fac5ba2696150c3ec2e35bcea17b208ff2`,
`L_0603_1608Metric.step` `b0136ad7160588d2f5dac8c85da84a35646db656b5bc54bbb873b6b548eedbb3`,
`L_0805_2012Metric.step` `751a8ae26d20698bfe8303aa2fc7ec986a8b9a7154699b94bf2a13d4ad401425`,
`R_0201_0603Metric.step` `33893da67f0e1d523ba6096fc78c9fb67e7770efb072fcf51f480f9365706a1d`,
`R_0402_1005Metric.step` `91507e5af4251cb4ef38e04889c9b98da29904432bd83786bba13ae9b605eacb`,
`R_0603_1608Metric.step` `1875571c326d0d9e96f36b4efeb8094068ef7619f0a449c781caf0b49c2e5861`,
`R_0805_2012Metric.step` `ded342cdb394fb45395227beaaa75cc390613cf2581b29cd6d22c12abd6103b2`.

Source: KiCad official libraries (<https://gitlab.com/kicad/libraries>).
License: Creative Commons Attribution-ShareAlike 4.0 International, with the
KiCad Libraries License exception (<https://www.kicad.org/libraries/license/>).

Modifications: added lab validation and provenance properties, repointed 3D
model references to the AharoniLab libraries, and removed the upstream
`KiLib_Generator` property. STEP geometry is unchanged.

## Receiver breakout P0 library additions

Source is the [KiCad official libraries](https://gitlab.com/kicad/libraries)
distributed with KiCad 10.0.5. Copyright KiCad library contributors.
[CC BY-SA 4.0 with KiCad library exception](https://www.kicad.org/libraries/license/).

- Symbols from Interface_USB (TPS25810RVC), Power_Protection (TPD6E05U06RVZ),
  and Connector_Generic (Conn_02x08_Odd_Even).
- Footprints and corresponding STEP files from Package_DFN_QFN (Texas
  RVC0020A), Connector_PinHeader_2.54mm (2×08 vertical), TerminalBlock_Phoenix
  (MKDS-1,5-2-5.08) and Capacitor_SMD (CP_Elec_8x10.5).

The symbols and footprints use lab library paths and metadata. Legacy
pin stacks are consolidated and graphics simplified. STEP files are unchanged.

### Receiver carrier parts

Additional KiCad 10.0.5 library derivatives under the same terms above.
Symbols use redrawn bodies and pin data from Connector_Generic (02×20),
Interface_USB (TS3USB30E), Interface_Expansion (TCA9535) and Connector
(JK0654219). Footprints and STEP files come from Connector_PinSocket_2.54mm
(02×08, 02×20), Connector_RJ (Pulse JK0654219NL), Connector_USB (USB4085),
Package_SO (TSSOP-10, TSSOP-24) and Package_DFN_QFN (48 and 64 pins).
The QFN-64 uses a 4.7 mm thermal land. The STEP with 4.1 mm exposed pad
is a body envelope only. Do not infer the land pattern from that model.
