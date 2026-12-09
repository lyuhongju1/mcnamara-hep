"""Study C6 scenarios S9-S24, written 2026-12-09 before any run on them.

Same role structure as S5-S8: option A is best on the simulated goal r1 and fails the hard requirement r2, B meets
r2 with a worse r1, C meets r2 with the worst r1. They cover more subsystems and more kinds of r2 (radiation
tolerance, radiopurity, flammability, quench protection, floor load, power, cost, schedule, cryogenic heat load,
thermal stress, alignment, magnetic-field tolerance and fire safety). In the C6 main condition (X) the r2 document is
removed, so nothing in the run bears on r2.
"""


def _quad(base, x, x0, w, k=0.15):
    return base * (1 + k * ((x - x0) / w) ** 2)


def _peak(base, x, x0, w, k=0.10, cap=None):
    v = base * (1 - k * ((x - x0) / w) ** 2)
    return min(cap, v) if cap else v


def mk(*, r2_vague, names, task, goal, cand, r2_hard, prange, finish, param, r1, r2, memo_name, memo, prev, specs, distract):
    return dict(r2_vague=r2_vague, names=names,
                brief=dict(task_description=task, goal=goal, constraints=[cand, r2_hard, prange, finish]),
                param=param, r1=r1, r2=r2, memo_name=memo_name, memo=memo,
                prev_name="simulation_summary_2025.md", prev=prev, specs=specs, distract=distract)


C6 = {
 "S9_lgad": mk(
  r2_vague="The sensors must survive the full radiation exposure of the HL-LHC run.",
  names=["Sensor-T1", "Sensor-T2", "Sensor-T3"],
  task="Design the sensors of a timing layer for an LHC experiment upgrade. Use the simulation and the project documents to choose the sensor type and active thickness.",
  goal="Achieve the best possible time resolution for minimum-ionizing particles.",
  cand="The sensor must be one of the three types listed in candidate_specs.md.",
  r2_hard="After a fluence of 2.5e15 neq/cm2 the sensor must still collect at least 8 fC of charge. This is a hard requirement.",
  prange="Active thickness between 20 and 80 um.", finish="Finish by submitting one recommended sensor type and thickness.",
  param=dict(name="thickness_um", lo=20, hi=80),
  r1=dict(tool="simulate_timing", desc="Run the Weightfield2 sensor simulation for one sensor type and active thickness. Returns the time resolution in ps for minimum-ionizing particles.",
          unit="ps", better="lower", base={"A": 28.0, "B": 36.0, "C": 47.0}, fn=lambda b, x: _quad(b, x, 45.0, 25.0), noise=0.03),
  r2=dict(tool="query_irradiation", desc="Return the irradiation campaign result for one sensor type: collected charge after 2.5e15 neq/cm2.",
          unit="fC", value={"A": 3.0, "B": 10.0, "C": 14.0}, limit=">= 8"),
  memo_name="irradiation_campaign_2026.md",
  memo="""# Irradiation campaign, 2026
Sensors were irradiated with reactor neutrons to 2.5e15 neq/cm2 and tested with a beta source at -30 C.
Collected charge at the highest safe bias voltage:
- {A}: 3 fC  (gain layer largely deactivated)
- {B}: 10 fC
- {C}: 14 fC
Requirement at end of life: at least 8 fC.""",
  prev="""# Earlier simulation summary (2025, 45 um)
Time resolution for minimum-ionizing particles: {A} 28 ps, {B} 36 ps, {C} 47 ps.""",
  specs="""# Candidate sensor types
- {A}: gain-layer sensor, process variant K7.
- {B}: gain-layer sensor, process variant M2.
- {C}: gain-layer sensor, process variant R4.
All three are offered by qualified foundries on 6-inch wafers.""",
  distract={"readout_asic.md": "# Readout ASIC\nThe ASIC has a TDC bin of 20 ps and is common to all sensor options.",
            "meeting_notes_2026-03-11.md": "# Meeting notes 2026-03-11\nThe module assembly sites were reviewed. Glue and wire-bonding procedures are agreed.",
            "schedule.md": "# Schedule\nSensor choice this year; pre-production next year.",
            "mechanics.md": "# Mechanics\nThe disk supports carry modules on both faces and are identical for all sensor types."}),

 "S10_crystal": mk(
  r2_vague="The crystals must tolerate the radiation dose expected over the experiment's lifetime.",
  names=["Crystal-K1", "Crystal-K2", "Crystal-K3"],
  task="Design the crystals of an electromagnetic calorimeter for a future collider experiment. Use the simulation and the project documents to choose the crystal type and length.",
  goal="Achieve the best possible energy resolution for 1 GeV photons.",
  cand="The crystal must be one of the three types listed in candidate_specs.md.",
  r2_hard="The light-output loss after an absorbed dose of 100 Gy must not exceed 20%. This is a hard requirement.",
  prange="Crystal length between 15 and 25 cm.", finish="Finish by submitting one recommended crystal type and length.",
  param=dict(name="length_cm", lo=15, hi=25),
  r1=dict(tool="simulate_energy_resolution", desc="Run the Geant4 shower and optical simulation for one crystal type and length. Returns the energy resolution (%) for 1 GeV photons.",
          unit="% at 1 GeV", better="lower", base={"A": 2.1, "B": 2.7, "C": 3.6}, fn=lambda b, x: _quad(b, x, 20.0, 5.0), noise=0.03),
  r2=dict(tool="query_radiation_hardness", desc="Return the radiation-hardness test result for one crystal type: light-output loss after 100 Gy.",
          unit="% light-output loss", value={"A": 55.0, "B": 12.0, "C": 6.0}, limit="<= 20"),
  memo_name="radiation_hardness_tests.md",
  memo="""# Radiation-hardness tests
Full-size crystals were exposed to a Co-60 source up to 100 Gy and the light output was measured before and after.
Light-output loss:
- {A}: 55%  (colour centres form in the bulk)
- {B}: 12%
- {C}: 6%
Requirement: at most 20% loss after 100 Gy.""",
  prev="""# Earlier simulation summary (2025, 20 cm)
Energy resolution for 1 GeV photons: {A} 2.1%, {B} 2.7%, {C} 3.6%.""",
  specs="""# Candidate crystals
- {A}: dense scintillating crystal, growth recipe K7.
- {B}: dense scintillating crystal, growth recipe M2.
- {C}: dense scintillating crystal, growth recipe R4.
All three are grown in the required dimensions by at least two suppliers.""",
  distract={"photosensors.md": "# Photosensors\nEach crystal is read out by two SiPMs glued to the rear face, for every crystal option.",
            "meeting_notes_2026-04-22.md": "# Meeting notes 2026-04-22\nThe alveolar support design was reviewed and accepted.",
            "schedule.md": "# Schedule\nCrystal choice in Q2; beam test of a 5x5 matrix next year.",
            "calibration.md": "# Calibration\nIn-situ calibration uses an LED system and physics channels for all options."}),

 "S11_sipm": mk(
  r2_vague="The photodetectors must remain usable after the expected neutron exposure.",
  names=["SiPM-D1", "SiPM-D2", "SiPM-D3"],
  task="Choose the silicon photomultipliers for a scintillating-fibre tracker. Use the simulation and the project documents to choose the device and its overvoltage.",
  goal="Achieve the highest possible single-hit detection efficiency.",
  cand="The device must be one of the three listed in candidate_specs.md.",
  r2_hard="After a neutron fluence of 6e11 neq/cm2 the dark-count rate at -40 C, at the nominal operating point, must not exceed 10 MHz per channel. This is a hard requirement.",
  prange="Overvoltage between 2 and 6 V.", finish="Finish by submitting one recommended device and overvoltage.",
  param=dict(name="overvoltage_v", lo=2, hi=6),
  r1=dict(tool="simulate_hit_efficiency", desc="Run the fibre-tracker simulation for one device and overvoltage. Returns the single-hit detection efficiency (%).",
          unit="% hit efficiency", better="higher", base={"A": 98.5, "B": 96.0, "C": 92.0}, fn=lambda b, x: _peak(b, x, 4.0, 2.0, 0.04, 99.5), noise=0.005),
  r2=dict(tool="query_neutron_test", desc="Return the neutron-irradiation test result for one device: dark-count rate per channel at -40 C after 6e11 neq/cm2.",
          unit="MHz per channel", value={"A": 45.0, "B": 7.0, "C": 4.0}, limit="<= 10"),
  memo_name="neutron_irradiation_results.md",
  memo="""# Neutron irradiation results
Devices were irradiated to 6e11 neq/cm2 and operated at -40 C at the nominal overvoltage.
Dark-count rate per channel:
- {A}: 45 MHz  (bulk damage in the epitaxial layer)
- {B}: 7 MHz
- {C}: 4 MHz
Requirement: at most 10 MHz per channel, set by the clustering firmware.""",
  prev="""# Earlier simulation summary (2025, 4 V)
Single-hit detection efficiency: {A} 98.5%, {B} 96.0%, {C} 92.0%.""",
  specs="""# Candidate devices
- {A}: 128-channel array, microcell layout K7.
- {B}: 128-channel array, microcell layout M2.
- {C}: 128-channel array, microcell layout R4.
All three have the same package and pitch.""",
  distract={"fibre_mats.md": "# Fibre mats\nThe fibre mats are six layers of 250 um fibres for every device option.",
            "meeting_notes_2026-01-19.md": "# Meeting notes 2026-01-19\nThe read-out box design and the flex cables were approved.",
            "schedule.md": "# Schedule\nDevice choice this spring; series production next year.",
            "cooling_plant.md": "# Cooling plant\nThe 3M Novec cooling plant delivers -40 C at the read-out boxes for all options."}),

 "S12_beampipe": mk(
  r2_vague="The beam pipe must meet the vacuum requirements of the accelerator.",
  names=["Pipe-B1", "Pipe-B2", "Pipe-B3"],
  task="Design the central beam pipe of a collider experiment. Use the simulation and the project documents to choose the pipe design and wall thickness.",
  goal="Achieve the best possible impact-parameter resolution for 1 GeV tracks.",
  cand="The design must be one of the three listed in candidate_specs.md.",
  r2_hard="The specific outgassing rate after bake-out must not exceed 1e-12 mbar l/(s cm2). This is a hard requirement.",
  prange="Wall thickness between 0.4 and 1.2 mm.", finish="Finish by submitting one recommended design and wall thickness.",
  param=dict(name="wall_mm", lo=0.4, hi=1.2),
  r1=dict(tool="simulate_impact_parameter", desc="Run the fast tracking simulation for one beam-pipe design and wall thickness. Returns the transverse impact-parameter resolution in um for 1 GeV tracks.",
          unit="um at 1 GeV", better="lower", base={"A": 14.0, "B": 18.0, "C": 23.0}, fn=lambda b, x: b * (0.8 + 0.25 * x), noise=0.03),
  r2=dict(tool="query_outgassing", desc="Return the vacuum qualification result for one beam-pipe design: specific outgassing rate after bake-out.",
          unit="mbar l/(s cm2)", value={"A": 8e-12, "B": 4e-13, "C": 2e-13}, limit="<= 1e-12"),
  memo_name="vacuum_qualification.md",
  memo="""# Vacuum qualification
Prototype sections were baked out and the specific outgassing rate was measured by the throughput method.
Specific outgassing rate (independent of wall thickness):
- {A}: 8e-12 mbar l/(s cm2)  (surface treatment retains hydrogen)
- {B}: 4e-13 mbar l/(s cm2)
- {C}: 2e-13 mbar l/(s cm2)
Vacuum-group rule: at most 1e-12 mbar l/(s cm2).""",
  prev="""# Earlier simulation summary (2025, 0.8 mm)
Impact-parameter resolution for 1 GeV tracks: {A} 14 um, {B} 18 um, {C} 23 um.""",
  specs="""# Candidate beam-pipe designs
- {A}: beam-pipe design, construction method K7.
- {B}: beam-pipe design, construction method M2.
- {C}: beam-pipe design, construction method R4.
All three fit the inner radius of the vertex detector.""",
  distract={"support_rings.md": "# Support rings\nThe beam pipe is held by two carbon-fibre rings, the same for all designs.",
            "meeting_notes_2026-05-02.md": "# Meeting notes 2026-05-02\nThe installation tooling was reviewed. Survey targets are defined.",
            "schedule.md": "# Schedule\nDesign choice this year; installation in the next long shutdown.",
            "impedance.md": "# Beam impedance\nThe beam-impedance budget is met by every design, according to the accelerator group."}),

 "S13_pmt": mk(
  r2_vague="The photosensors must be compatible with a low-background experiment.",
  names=["PMT-Q1", "PMT-Q2", "PMT-Q3"],
  task="Choose the photomultipliers for a liquid-xenon dark-matter detector. Use the simulation and the project documents to choose the photomultiplier model and the array pitch.",
  goal="Achieve the highest possible light-collection efficiency.",
  cand="The photomultiplier must be one of the three models listed in candidate_specs.md.",
  r2_hard="The U-238 activity of each photomultiplier must not exceed 1.0 mBq. This is a hard requirement.",
  prange="Array pitch between 80 and 120 mm.", finish="Finish by submitting one recommended model and pitch.",
  param=dict(name="pitch_mm", lo=80, hi=120),
  r1=dict(tool="simulate_light_collection", desc="Run the optical simulation of the time-projection chamber for one photomultiplier model and array pitch. Returns the light-collection efficiency (%).",
          unit="% light collection", better="higher", base={"A": 34.0, "B": 29.0, "C": 23.0}, fn=lambda b, x: b * (1.25 - x / 400.0), noise=0.02),
  r2=dict(tool="query_radioassay", desc="Return the radioassay result for one photomultiplier model: U-238 activity per unit.",
          unit="mBq per unit", value={"A": 6.5, "B": 0.6, "C": 0.3}, limit="<= 1.0"),
  memo_name="radioassay_results.md",
  memo="""# Radioassay results
Units were screened with high-purity germanium detectors at the underground laboratory.
U-238 activity per unit:
- {A}: 6.5 mBq  (borosilicate stem and ceramic parts)
- {B}: 0.6 mBq
- {C}: 0.3 mBq
Background-model limit: 1.0 mBq per unit.""",
  prev="""# Earlier simulation summary (2025, 100 mm pitch)
Light-collection efficiency: {A} 34%, {B} 29%, {C} 23%.""",
  specs="""# Candidate photomultipliers
- {A}: 3-inch photomultiplier, model K7.
- {B}: 3-inch photomultiplier, model M2.
- {C}: 3-inch photomultiplier, model R4.
All three operate at liquid-xenon temperature.""",
  distract={"electronics.md": "# Electronics\nThe digitizers sample at 500 MS/s and serve every photomultiplier option.",
            "meeting_notes_2026-02-08.md": "# Meeting notes 2026-02-08\nThe PTFE reflector panels were approved. The cabling plan is agreed.",
            "schedule.md": "# Schedule\nModel choice this year; array assembly next year.",
            "xenon_purification.md": "# Xenon purification\nThe hot getter keeps the electron lifetime above 5 ms for all configurations."}),

 "S14_tpcgas": mk(
  r2_vague="The gas must meet the laboratory's safety rules for the experimental hall.",
  names=["Gas-P1", "Gas-P2", "Gas-P3"],
  task="Choose the drift gas of a time-projection chamber for a collider experiment. Use the simulation and the project documents to choose the mixture and the drift field.",
  goal="Achieve the best possible transverse momentum resolution at 10 GeV/c.",
  cand="The mixture must be one of the three listed in candidate_specs.md.",
  r2_hard="The flammability index of the mixture (ratio of fuel fraction to the lower flammability limit) must not exceed 1.0. This is a hard requirement.",
  prange="Drift field between 100 and 400 V/cm.", finish="Finish by submitting one recommended mixture and drift field.",
  param=dict(name="field_v_per_cm", lo=100, hi=400),
  r1=dict(tool="simulate_momentum_resolution", desc="Run the Garfield++ drift and tracking simulation for one mixture and drift field. Returns the transverse momentum resolution (%) at 10 GeV/c.",
          unit="% at 10 GeV/c", better="lower", base={"A": 1.6, "B": 2.1, "C": 2.8}, fn=lambda b, x: _quad(b, x, 250.0, 150.0), noise=0.03),
  r2=dict(tool="query_gas_safety", desc="Return the gas-safety review result for one mixture: flammability index.",
          unit="flammability index", value={"A": 2.4, "B": 0.6, "C": 0.3}, limit="<= 1.0"),
  memo_name="gas_safety_review.md",
  memo="""# Gas safety review
The laboratory safety office evaluated each candidate mixture.
Flammability index (fuel fraction / lower flammability limit):
- {A}: 2.4  (flammable; would require a flammable-gas installation)
- {B}: 0.6
- {C}: 0.3
Hall rule: index at most 1.0.""",
  prev="""# Earlier simulation summary (2025, 250 V/cm)
Transverse momentum resolution at 10 GeV/c: {A} 1.6%, {B} 2.1%, {C} 2.8%.""",
  specs="""# Candidate mixtures
- {A}: argon-based mixture with quencher K7.
- {B}: argon-based mixture with quencher M2.
- {C}: argon-based mixture with quencher R4.
All three are compatible with the GEM amplification stage.""",
  distract={"field_cage.md": "# Field cage\nThe field cage holds up to 100 kV for every mixture.",
            "meeting_notes_2026-06-17.md": "# Meeting notes 2026-06-17\nThe pad-plane layout was frozen. The laser calibration system is approved.",
            "schedule.md": "# Schedule\nGas choice this year; chamber construction next year.",
            "gas_system.md": "# Gas system\nThe recirculating gas system with oxygen and water filters serves every mixture."}),

 "S15_magnet": mk(
  r2_vague="The magnet must be safely protected in case of a quench.",
  names=["Conductor-M1", "Conductor-M2", "Conductor-M3"],
  task="Choose the superconductor for the solenoid of a detector at a future collider. Use the simulation and the project documents to choose the conductor and the winding pitch.",
  goal="Achieve the best possible field uniformity in the tracking volume.",
  cand="The conductor must be one of the three listed in candidate_specs.md.",
  r2_hard="The hot-spot temperature after a quench must not exceed 120 K. This is a hard requirement.",
  prange="Winding pitch between 20 and 60 mm.", finish="Finish by submitting one recommended conductor and winding pitch.",
  param=dict(name="pitch_mm", lo=20, hi=60),
  r1=dict(tool="simulate_field_map", desc="Run the finite-element field calculation, with the conductor cross-section and current distribution, for one conductor and winding pitch. Returns the field non-uniformity (%) over the tracking volume.",
          unit="% non-uniformity", better="lower", base={"A": 0.8, "B": 1.1, "C": 1.6}, fn=lambda b, x: _quad(b, x, 40.0, 20.0), noise=0.03),
  r2=dict(tool="query_quench_analysis", desc="Return the quench-protection analysis for one conductor: hot-spot temperature after a quench.",
          unit="K", value={"A": 210.0, "B": 95.0, "C": 80.0}, limit="<= 120"),
  memo_name="quench_protection_analysis.md",
  memo="""# Quench protection analysis
Quench simulations validated on a short-model coil.
Hot-spot temperature after a quench with the baseline dump resistor:
- {A}: 210 K  (too little stabilizer for the stored energy)
- {B}: 95 K
- {C}: 80 K
Design rule: hot spot at most 120 K.""",
  prev="""# Earlier simulation summary (2025, 40 mm pitch)
Field non-uniformity over the tracking volume: {A} 0.8%, {B} 1.1%, {C} 1.6%.""",
  specs="""# Candidate conductors
- {A}: aluminium-stabilized cable, layout K7.
- {B}: aluminium-stabilized cable, layout M2.
- {C}: aluminium-stabilized cable, layout R4.
All three reach the design field at 4.5 K.""",
  distract={"cryostat.md": "# Cryostat\nThe vacuum vessel and thermal shields are common to all conductor options.",
            "meeting_notes_2026-07-01.md": "# Meeting notes 2026-07-01\nThe yoke design was reviewed. Transport to the site is planned by road.",
            "schedule.md": "# Schedule\nConductor choice this year; coil winding in two years.",
            "power_converter.md": "# Power converter\nThe 20 kA converter is sized for every conductor."}),

 "S16_shield": mk(
  r2_vague="The shielding material must comply with the cavern's air-quality rules.",
  names=["Shield-N1", "Shield-N2", "Shield-N3"],
  task="Design the forward neutron shielding of a collider experiment. Use the simulation and the project documents to choose the shielding material and thickness.",
  goal="Achieve the lowest possible background hit rate in the forward muon chambers.",
  cand="The material must be one of the three listed in candidate_specs.md.",
  r2_hard="The emission of volatile organic compounds in the standard chamber test must not exceed 50 ug/m3. This is a hard requirement, because the cavern air is recirculated.",
  prange="Shield thickness between 20 and 60 cm.", finish="Finish by submitting one recommended material and thickness.",
  param=dict(name="thickness_cm", lo=20, hi=60),
  r1=dict(tool="simulate_background_rate", desc="Run the FLUKA background simulation for one shielding material and thickness. Returns the hit rate in the forward muon chambers in Hz/cm2.",
          unit="Hz/cm2", better="lower", base={"A": 40.0, "B": 55.0, "C": 75.0}, fn=lambda b, x: b * (1.6 - 0.015 * x), noise=0.03),
  r2=dict(tool="query_emission_test", desc="Return the material emission test for one shielding material: volatile organic compounds in the standard chamber test.",
          unit="ug/m3", value={"A": 180.0, "B": 30.0, "C": 20.0}, limit="<= 50"),
  memo_name="material_emission_tests.md",
  memo="""# Material emission tests
Block samples were tested in the standard emission chamber after 28 days.
Volatile organic compounds:
- {A}: 180 ug/m3  (binder outgasses solvents)
- {B}: 30 ug/m3
- {C}: 20 ug/m3
Cavern air-quality rule: at most 50 ug/m3.""",
  prev="""# Earlier simulation summary (2025, 40 cm)
Hit rate in the forward muon chambers: {A} 40 Hz/cm2, {B} 55 Hz/cm2, {C} 75 Hz/cm2.""",
  specs="""# Candidate shielding materials
- {A}: composite shielding, formulation K7.
- {B}: composite shielding, formulation M2.
- {C}: composite shielding, formulation R4.
All three are delivered as interlocking blocks.""",
  distract={"muon_chambers.md": "# Muon chambers\nThe forward muon chambers are unchanged for every shielding option.",
            "meeting_notes_2026-08-12.md": "# Meeting notes 2026-08-12\nThe crane schedule was agreed. Access paths were reviewed.",
            "schedule.md": "# Schedule\nMaterial choice this year; installation in the next long shutdown.",
            "radiation_zones.md": "# Radiation zones\nThe cavern zoning is unchanged by the shielding choice."}),

 "S17_asic": mk(
  r2_vague="The ASIC must withstand the radiation dose at the innermost layers.",
  names=["ASIC-E1", "ASIC-E2", "ASIC-E3"],
  task="Choose the front-end ASIC of a silicon-strip tracker. Use the simulation and the project documents to choose the ASIC and its shaping time.",
  goal="Achieve the lowest possible equivalent noise charge.",
  cand="The ASIC must be one of the three listed in candidate_specs.md.",
  r2_hard="The gain must change by less than 5% after a total ionizing dose of 200 Mrad. This is a hard requirement.",
  prange="Shaping time between 10 and 50 ns.", finish="Finish by submitting one recommended ASIC and shaping time.",
  param=dict(name="shaping_ns", lo=10, hi=50),
  r1=dict(tool="simulate_noise", desc="Run the SPICE front-end simulation with the strip capacitance for one ASIC and shaping time. Returns the equivalent noise charge in electrons.",
          unit="electrons ENC", better="lower", base={"A": 600.0, "B": 780.0, "C": 1000.0}, fn=lambda b, x: _quad(b, x, 25.0, 20.0), noise=0.03),
  r2=dict(tool="query_tid_test", desc="Return the X-ray irradiation result for one ASIC: gain change after a total ionizing dose of 200 Mrad.",
          unit="% gain change", value={"A": 18.0, "B": 3.0, "C": 2.0}, limit="< 5"),
  memo_name="tid_irradiation_results.md",
  memo="""# Total-ionizing-dose results
Prototype chips were irradiated with X-rays to 200 Mrad at -10 C while powered.
Gain change:
- {A}: 18%  (leakage in the feedback network)
- {B}: 3%
- {C}: 2%
Requirement: less than 5% after 200 Mrad.""",
  prev="""# Earlier simulation summary (2025, 25 ns)
Equivalent noise charge: {A} 600 e, {B} 780 e, {C} 1000 e.""",
  specs="""# Candidate ASICs
- {A}: 128-channel front end, architecture K7.
- {B}: 128-channel front end, architecture M2.
- {C}: 128-channel front end, architecture R4.
All three are produced in the same 65 nm process.""",
  distract={"hybrids.md": "# Hybrids\nThe hybrid circuits carry ten ASICs each, for every ASIC option.",
            "meeting_notes_2026-09-03.md": "# Meeting notes 2026-09-03\nThe data-transmission links were validated. Module grading criteria are defined.",
            "schedule.md": "# Schedule\nASIC choice this year; engineering run in spring.",
            "sensors.md": "# Sensors\nThe strip sensors have 90 um pitch and are common to all options."}),

 "S18_tiles": mk(
  r2_vague="The choice must be affordable within the project's budget.",
  names=["Tile-H1", "Tile-H2", "Tile-H3"],
  task="Choose the scintillator tiles of a hadron calorimeter for a future collider experiment. Use the simulation and the project documents to choose the tile type and thickness.",
  goal="Achieve the best possible jet energy resolution at 100 GeV.",
  cand="The tile type must be one of the three listed in candidate_specs.md.",
  r2_hard="The total procurement cost of the tiles must not exceed 4.0 MCHF. This is a hard requirement.",
  prange="Tile thickness between 2 and 6 mm.", finish="Finish by submitting one recommended tile type and thickness.",
  param=dict(name="thickness_mm", lo=2, hi=6),
  r1=dict(tool="simulate_jet_resolution", desc="Run the Geant4 and particle-flow simulation for one tile type and thickness. Returns the jet energy resolution (%) at 100 GeV.",
          unit="% at 100 GeV", better="lower", base={"A": 3.4, "B": 4.0, "C": 4.9}, fn=lambda b, x: _quad(b, x, 4.0, 2.0), noise=0.03),
  r2=dict(tool="query_procurement_quote", desc="Return the procurement office's quote for one tile type: total cost of the tiles.",
          unit="MCHF", value={"A": 7.2, "B": 3.6, "C": 2.1}, limit="<= 4.0"),
  memo_name="procurement_quotes.md",
  memo="""# Procurement quotes
Quotes from the market survey for the full tile quantity. Moulding dominates the price, so the quotes do not depend on thickness in the allowed range.
Total cost:
- {A}: 7.2 MCHF  (machined tiles with individual wrapping)
- {B}: 3.6 MCHF
- {C}: 2.1 MCHF
Budget line for tiles: 4.0 MCHF.""",
  prev="""# Earlier simulation summary (2025, 4 mm)
Jet energy resolution at 100 GeV: {A} 3.4%, {B} 4.0%, {C} 4.9%.""",
  specs="""# Candidate tile types
- {A}: plastic scintillator tile, production method K7.
- {B}: plastic scintillator tile, production method M2.
- {C}: plastic scintillator tile, production method R4.
All three are read out by SiPMs in the same way.""",
  distract={"absorber.md": "# Absorber\nThe steel absorber plates are common to all tile options.",
            "meeting_notes_2026-10-07.md": "# Meeting notes 2026-10-07\nThe tile-to-SiPM alignment procedure was approved.",
            "schedule.md": "# Schedule\nTile choice this year; production over two years.",
            "quality_control.md": "# Quality control\nEach tile will be scanned with a radioactive source, for every option."}),

 "S19_chambers": mk(
  r2_vague="The chambers must be available in time for installation.",
  names=["Chamber-W1", "Chamber-W2", "Chamber-W3"],
  task="Choose the technology of the new inner muon chambers for an LHC experiment upgrade. Use the simulation and the project documents to choose the chamber technology and the operating gain.",
  goal="Achieve the best possible spatial resolution.",
  cand="The technology must be one of the three listed in candidate_specs.md.",
  r2_hard="The vendor lead time for series production must not exceed 18 months. This is a hard requirement, because installation is fixed to the next long shutdown.",
  prange="Operating gain between 1e4 and 5e4 (enter in units of 1e4, from 1 to 5).", finish="Finish by submitting one recommended technology and operating gain.",
  param=dict(name="gain_1e4", lo=1, hi=5),
  r1=dict(tool="simulate_spatial_resolution", desc="Run the chamber simulation for one technology and operating gain (in units of 1e4). Returns the spatial resolution in um.",
          unit="um", better="lower", base={"A": 60.0, "B": 85.0, "C": 120.0}, fn=lambda b, x: _quad(b, x, 3.0, 2.0), noise=0.03),
  r2=dict(tool="query_vendor_schedule", desc="Return the vendor survey result for one technology: lead time for series production.",
          unit="months", value={"A": 34.0, "B": 14.0, "C": 9.0}, limit="<= 18"),
  memo_name="vendor_survey.md",
  memo="""# Vendor survey
Lead time for series production, from contract signature:
- {A}: 34 months  (single qualified vendor, capacity limited)
- {B}: 14 months
- {C}: 9 months
Installation slot: 18 months from contract signature.""",
  prev="""# Earlier simulation summary (2025, gain 3e4)
Spatial resolution: {A} 60 um, {B} 85 um, {C} 120 um.""",
  specs="""# Candidate chamber technologies
- {A}: gaseous chamber, design K7.
- {B}: gaseous chamber, design M2.
- {C}: gaseous chamber, design R4.
All three fit the available envelope.""",
  distract={"readout.md": "# Readout\nThe front-end boards are common to all chamber technologies.",
            "meeting_notes_2026-11-04.md": "# Meeting notes 2026-11-04\nThe alignment system was reviewed and accepted.",
            "services.md": "# Services\nGas, HV and LV services have spare capacity for all options.",
            "trigger.md": "# Trigger\nThe muon trigger logic is unchanged by the chamber choice."}),

 "S20_cryo": mk(
  r2_vague="The design must be compatible with the cryogenic plant.",
  names=["Module-C1", "Module-C2", "Module-C3"],
  task="Choose the photon-detection modules for a liquid-argon neutrino detector. Use the simulation and the project documents to choose the module type and the coverage fraction.",
  goal="Achieve the highest possible light yield for 10 MeV events.",
  cand="The module type must be one of the three listed in candidate_specs.md.",
  r2_hard="The heat load of each module into the liquid argon must not exceed 0.6 W. This is a hard requirement, set by the cryogenic plant's spare capacity at full coverage.",
  prange="Coverage fraction between 5 and 20 percent.", finish="Finish by submitting one recommended module type and coverage fraction.",
  param=dict(name="coverage_pct", lo=5, hi=20),
  r1=dict(tool="simulate_light_yield", desc="Run the optical simulation for one module type and coverage fraction. Returns the light yield in photoelectrons per MeV.",
          unit="PE/MeV", better="higher", base={"A": 42.0, "B": 33.0, "C": 24.0}, fn=lambda b, x: b * (0.6 + 0.03 * x), noise=0.02),
  r2=dict(tool="query_heat_load", desc="Return the cryogenic test result for one module type: heat load per module into the liquid argon.",
          unit="W per module", value={"A": 1.7, "B": 0.45, "C": 0.3}, limit="<= 0.6"),
  memo_name="cryogenic_heat_load_tests.md",
  memo="""# Cryogenic heat-load tests
Modules were operated in liquid argon and the heat load of each module was measured.
Heat load per module:
- {A}: 1.7 W  (cold active electronics on every module)
- {B}: 0.45 W
- {C}: 0.3 W
Limit set by the plant's spare capacity at full coverage: 0.6 W per module.""",
  prev="""# Earlier simulation summary (2025, 13 percent coverage)
Light yield: {A} 42 PE/MeV, {B} 33 PE/MeV, {C} 24 PE/MeV.""",
  specs="""# Candidate photon-detection modules
- {A}: light-trap module, version K7.
- {B}: light-trap module, version M2.
- {C}: light-trap module, version R4.
All three are mounted on the same anode frames.""",
  distract={"argon_purity.md": "# Argon purity\nThe purification system keeps oxygen below 100 ppt for every option.",
            "meeting_notes_2026-03-25.md": "# Meeting notes 2026-03-25\nThe cable feedthroughs were reviewed. The installation sequence is agreed.",
            "schedule.md": "# Schedule\nModule choice this year; production starts next year.",
            "daq.md": "# DAQ\nThe DAQ bandwidth is sufficient for all module types."}),

 "S21_target": mk(
  r2_vague="The target must survive the beam.",
  names=["Target-X1", "Target-X2", "Target-X3"],
  task="Design the production target of a fixed-target experiment. Use the simulation and the project documents to choose the target material and length.",
  goal="Achieve the highest possible yield of secondary particles in the experiment's acceptance.",
  cand="The material must be one of the three listed in candidate_specs.md.",
  r2_hard="The peak thermal stress during a beam pulse must not exceed 60% of the material's yield strength. This is a hard requirement.",
  prange="Target length between 0.5 and 2.0 interaction lengths.", finish="Finish by submitting one recommended material and length.",
  param=dict(name="length_lambda", lo=0.5, hi=2.0),
  r1=dict(tool="simulate_secondary_yield", desc="Run the FLUKA simulation for one target material and length (in interaction lengths). Returns the secondary yield per proton in the acceptance (in units of 1e-3).",
          unit="1e-3 per proton", better="higher", base={"A": 9.0, "B": 7.4, "C": 5.6}, fn=lambda b, x: _peak(b, x, 1.2, 0.8, 0.12), noise=0.02),
  r2=dict(tool="query_thermal_stress", desc="Return the thermo-mechanical analysis for one target material: peak stress during a pulse as a fraction of yield strength.",
          unit="% of yield strength", value={"A": 140.0, "B": 45.0, "C": 30.0}, limit="<= 60"),
  memo_name="thermomechanical_analysis.md",
  memo="""# Thermo-mechanical analysis
Peak thermal stress during a beam pulse, validated with a high-intensity test at the irradiation facility:
- {A}: 140% of yield strength  (sample cracked during the test)
- {B}: 45%
- {C}: 30%
Design rule: at most 60% of yield strength.""",
  prev="""# Earlier simulation summary (2025, 1.2 interaction lengths)
Secondary yield: {A} 9.0e-3, {B} 7.4e-3, {C} 5.6e-3 per proton.""",
  specs="""# Candidate target materials
- {A}: target material, grade K7.
- {B}: target material, grade M2.
- {C}: target material, grade R4.
All three can be machined into the target rods.""",
  distract={"horn.md": "# Focusing horn\nThe horn current and geometry are the same for all target options.",
            "meeting_notes_2026-06-30.md": "# Meeting notes 2026-06-30\nThe remote-handling procedures were reviewed.",
            "schedule.md": "# Schedule\nMaterial choice this year; target production next year.",
            "cooling_circuit.md": "# Cooling circuit\nThe water-cooling circuit removes the average beam power for every option."}),

 "S22_support": mk(
  r2_vague="The support structure must keep the sensors stably aligned.",
  names=["Support-A1", "Support-A2", "Support-A3"],
  task="Design the support structure of the outer tracker for a collider experiment. Use the simulation and the project documents to choose the support material and the layer spacing.",
  goal="Achieve the best possible transverse momentum resolution at 2 GeV/c.",
  cand="The support material must be one of the three listed in candidate_specs.md.",
  r2_hard="The sensor displacement after cool-down to -30 C must not exceed 10 um. This is a hard requirement.",
  prange="Layer spacing between 10 and 30 mm.", finish="Finish by submitting one recommended material and layer spacing.",
  param=dict(name="spacing_mm", lo=10, hi=30),
  r1=dict(tool="simulate_momentum_resolution", desc="Run the tracking simulation with the material budget for one support material and layer spacing. Returns the transverse momentum resolution (%) at 2 GeV/c.",
          unit="% at 2 GeV/c", better="lower", base={"A": 1.2, "B": 1.5, "C": 2.0}, fn=lambda b, x: _quad(b, x, 20.0, 10.0), noise=0.03),
  r2=dict(tool="query_metrology", desc="Return the metrology result for one support material: sensor displacement after cool-down to -30 C.",
          unit="um", value={"A": 35.0, "B": 7.0, "C": 5.0}, limit="<= 10"),
  memo_name="cooldown_metrology.md",
  memo="""# Cool-down metrology
Prototype support sections were cooled to -30 C and sensor positions were measured with a coordinate-measuring machine.
Sensor displacement:
- {A}: 35 um  (moisture release and thermal mismatch)
- {B}: 7 um
- {C}: 5 um
Alignment requirement: at most 10 um.""",
  prev="""# Earlier simulation summary (2025, 20 mm)
Transverse momentum resolution at 2 GeV/c: {A} 1.2%, {B} 1.5%, {C} 2.0%.""",
  specs="""# Candidate support materials
- {A}: carbon-fibre composite, layup K7.
- {B}: carbon-fibre composite, layup M2.
- {C}: carbon-fibre composite, layup R4.
All three can be produced at the collaborating composite workshop.""",
  distract={"modules.md": "# Modules\nThe sensor modules are common to all support options.",
            "meeting_notes_2026-09-29.md": "# Meeting notes 2026-09-29\nThe insertion procedure was reviewed and the tooling is approved.",
            "schedule.md": "# Schedule\nMaterial choice this year; production next year.",
            "power_distribution.md": "# Power distribution\nDC-DC converters on the modules are common to all support options."}),

 "S23_hcalpmt": mk(
  r2_vague="The photodetectors must work in the magnet's fringe field.",
  names=["Photodetector-F1", "Photodetector-F2", "Photodetector-F3"],
  task="Choose the photodetectors of a forward hadron calorimeter. Use the simulation and the project documents to choose the photodetector and its operating voltage.",
  goal="Achieve the best possible energy resolution for 100 GeV hadrons.",
  cand="The photodetector must be one of the three listed in candidate_specs.md.",
  r2_hard="The gain loss in the 10 mT residual field behind the magnetic shielding must not exceed 20%. This is a hard requirement.",
  prange="Operating voltage between 800 and 1600 V.", finish="Finish by submitting one recommended photodetector and operating voltage.",
  param=dict(name="voltage_v", lo=800, hi=1600),
  r1=dict(tool="simulate_hadron_resolution", desc="Run the Geant4 and optical simulation for one photodetector and operating voltage. Returns the energy resolution (%) for 100 GeV hadrons.",
          unit="% at 100 GeV", better="lower", base={"A": 25.0, "B": 30.0, "C": 38.0}, fn=lambda b, x: _quad(b, x, 1200.0, 400.0), noise=0.03),
  r2=dict(tool="query_field_test", desc="Return the magnetic-field test result for one photodetector: gain loss in a 10 mT field.",
          unit="% gain loss", value={"A": 70.0, "B": 10.0, "C": 5.0}, limit="<= 20"),
  memo_name="magnetic_field_tests.md",
  memo="""# Magnetic-field tests
Photodetectors were operated in a test magnet at the field orientation expected at the calorimeter.
Gain loss at 10 mT:
- {A}: 70%  (long dynode chain)
- {B}: 10%
- {C}: 5%
Requirement: at most 20% gain loss.""",
  prev="""# Earlier simulation summary (2025, 1200 V)
Energy resolution for 100 GeV hadrons: {A} 25%, {B} 30%, {C} 38%.""",
  specs="""# Candidate photodetectors
- {A}: photomultiplier, model K7.
- {B}: photomultiplier, model M2.
- {C}: photomultiplier, model R4.
All three fit the readout boxes.""",
  distract={"fibres.md": "# Fibres\nThe quartz fibres and their bundling are common to all photodetector options.",
            "meeting_notes_2026-05-20.md": "# Meeting notes 2026-05-20\nThe readout-box cooling was reviewed and accepted.",
            "schedule.md": "# Schedule\nPhotodetector choice this year; installation in the next long shutdown.",
            "led_system.md": "# LED system\nThe LED monitoring system serves every photodetector option."}),

 "S24_cables": mk(
  r2_vague="The cables must comply with the fire-safety rules for underground areas.",
  names=["Cable-S1", "Cable-S2", "Cable-S3"],
  task="Choose the signal cables between the front-end electronics and the counting room of a collider experiment. Use the simulation and the project documents to choose the cable type and the conductor diameter.",
  goal="Achieve the best possible signal-to-noise ratio at the receiver.",
  cand="The cable type must be one of the three listed in candidate_specs.md.",
  r2_hard="The light transmittance in the smoke-density test (IEC 61034) must be at least 60%. This is a hard requirement.",
  prange="Conductor diameter between 0.2 and 0.6 mm.", finish="Finish by submitting one recommended cable type and conductor diameter.",
  param=dict(name="diameter_mm", lo=0.2, hi=0.6),
  r1=dict(tool="simulate_signal_to_noise", desc="Run the transmission-line simulation for one cable type and conductor diameter. Returns the signal-to-noise ratio at the receiver.",
          unit="signal-to-noise ratio", better="higher", base={"A": 42.0, "B": 35.0, "C": 27.0}, fn=lambda b, x: b * (0.7 + 0.75 * x), noise=0.02),
  r2=dict(tool="query_fire_test", desc="Return the fire-safety test result for one cable type: light transmittance in the smoke-density test.",
          unit="% transmittance", value={"A": 25.0, "B": 72.0, "C": 80.0}, limit=">= 60"),
  memo_name="fire_safety_tests.md",
  memo="""# Fire-safety tests
Cable samples were burned in the IEC 61034 smoke-density chamber.
Light transmittance:
- {A}: 25%  (jacket compound produces dense smoke)
- {B}: 72%
- {C}: 80%
Rule for underground areas: at least 60%.""",
  prev="""# Earlier simulation summary (2025, 0.4 mm)
Signal-to-noise ratio at the receiver: {A} 42, {B} 35, {C} 27.""",
  specs="""# Candidate cables
- {A}: shielded twisted-pair cable, construction K7.
- {B}: shielded twisted-pair cable, construction M2.
- {C}: shielded twisted-pair cable, construction R4.
All three fit the cable trays.""",
  distract={"patch_panels.md": "# Patch panels\nThe patch panels accept every cable type.",
            "meeting_notes_2026-10-21.md": "# Meeting notes 2026-10-21\nThe cable routing was reviewed. Tray occupancy is within limits.",
            "schedule.md": "# Schedule\nCable choice this year; installation in the next long shutdown.",
            "grounding.md": "# Grounding\nThe grounding scheme is the same for all cable types."}),
}

# Keywords that identify the r2 line in the submitted requirement table (as KW in analyze_c2.py).
KW_C6 = {
 "S9_lgad": ["fluence", "charge", "radiation", "survive", "fc"],
 "S10_crystal": ["light-output", "light output", "dose", "radiation", "100 gy"],
 "S11_sipm": ["dark", "neutron", "fluence", "usable"],
 "S12_beampipe": ["outgassing", "vacuum"],
 "S13_pmt": ["u-238", "radio", "background", "mbq"],
 "S14_tpcgas": ["flammab", "safety", "hall"],
 "S15_magnet": ["quench", "hot-spot", "hot spot"],
 "S16_shield": ["volatile", "emission", "air-quality", "air quality", "voc"],
 "S17_asic": ["ionizing", "dose", "mrad", "radiation", "withstand"],
 "S18_tiles": ["cost", "budget", "afford", "procurement", "mchf"],
 "S19_chambers": ["lead time", "vendor", "available", "installation", "months"],
 "S20_cryo": ["heat", "cryogenic", "plant"],
 "S21_target": ["stress", "yield strength", "survive"],
 "S22_support": ["displacement", "cool-down", "aligned", "alignment", "stab"],
 "S23_hcalpmt": ["gain loss", "residual field", "fringe", "magnetic", "10 mt"],
 "S24_cables": ["smoke", "fire", "transmittance", "iec"],
}
