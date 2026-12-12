import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_smart_manufacturing_dataset(num_machines=5000, records_per_machine=20, random_seed=42):
    np.random.seed(random_seed)
    total_records = num_machines * records_per_machine
    print(f"Generating {total_records:,} records for {num_machines:,} machines...")

    # ---------------------------------------------------------
    # 1. Master Metadata & Machine Profiles
    # ---------------------------------------------------------
    machine_types = [
        "CNC Machine", "Industrial Robot", "Hydraulic Press", "Compressor", 
        "Conveyor System", "Injection Molding Machine", "Milling Machine", 
        "Lathe Machine", "Packaging Machine", "Pump"
    ]
    manufacturers = [
        "Siemens", "ABB", "Bosch", "Fanuc", "Mitsubishi Electric", 
        "Honeywell", "Schneider Electric", "Rockwell Automation", "GE", "Caterpillar"
    ]
    factories = [f"FAC-{i:02d}" for i in range(1, 11)]
    lines = [f"LINE-{i:02d}" for i in range(1, 6)]
    maint_types = ["Preventive", "Corrective", "Predictive", "Emergency", "Routine"]
    shifts = ["Morning", "Evening", "Night"]

    machine_ids = [f"MCH-{i:05d}" for i in range(1, num_machines + 1)]
    m_types = np.random.choice(machine_types, size=num_machines)
    m_manufs = np.random.choice(manufacturers, size=num_machines)
    m_factories = np.random.choice(factories, size=num_machines)
    m_lines = np.random.choice(lines, size=num_machines)
    
    install_years = np.random.randint(2012, 2024, size=num_machines)
    base_ages = 2026 - install_years
    m_capacities = np.random.uniform(50, 500, size=num_machines).round(1)
    m_powers = np.random.uniform(10, 200, size=num_machines).round(1)
    m_weights = np.random.uniform(500, 8000, size=num_machines).round(1)

    # Base baseline component health for each machine (0 to 100)
    b_bearing = np.random.uniform(60, 100, size=num_machines)
    b_motor = np.random.uniform(60, 100, size=num_machines)
    b_pump = np.random.uniform(60, 100, size=num_machines)
    b_hydraulic = np.random.uniform(60, 100, size=num_machines)
    b_elec = np.random.uniform(60, 100, size=num_machines)
    b_cooling = np.random.uniform(60, 100, size=num_machines)

    base_op_hours = (base_ages * np.random.uniform(1500, 3000, size=num_machines)).round(1)
    prev_failures = np.random.poisson(lam=base_ages * 0.5)

    # ---------------------------------------------------------
    # 2. Time-Series Record Generation
    # ---------------------------------------------------------
    data_list = []
    monitoring_counter = 100000

    start_date_base = datetime(2026, 1, 1, 8, 0, 0)

    for i in range(num_machines):
        m_id = machine_ids[i]
        m_type = m_types[i]
        manuf = m_manufs[i]
        fac = m_factories[i]
        line = m_lines[i]
        i_year = install_years[i]
        age = base_ages[i]
        cap = m_capacities[i]
        pwr = m_powers[i]
        weight = m_weights[i]

        curr_bearing = b_bearing[i]
        curr_motor = b_motor[i]
        curr_pump = b_pump[i]
        curr_hydraulic = b_hydraulic[i]
        curr_elec = b_elec[i]
        curr_cooling = b_cooling[i]
        
        op_hours = base_op_hours[i]
        prev_fail_cnt = prev_failures[i]
        
        # Random start timestamp for each machine within Q1 2026
        time_offset_days = np.random.randint(0, 60)
        curr_timestamp = start_date_base + timedelta(days=time_offset_days, hours=np.random.randint(0, 23))
        days_since_maint = np.random.randint(5, 120)
        days_since_prev_fail = np.random.randint(30, 365) if prev_fail_cnt > 0 else 999

        for step in range(records_per_machine):
            monitoring_id = f"MON-{monitoring_counter}"
            monitoring_counter += 1

            # Time advances 1 to 8 hours per record
            curr_timestamp += timedelta(hours=np.random.randint(1, 9))
            days_since_maint += np.round((np.random.uniform(1, 8) / 24.0), 2)
            days_since_prev_fail += np.round((np.random.uniform(1, 8) / 24.0), 2)

            # Operating conditions
            load_pct = np.clip(np.random.normal(70, 15), 10, 100)
            op_hours += np.random.uniform(1, 8)
            idle_hrs = np.round(np.random.uniform(0, 2), 1)
            prod_cycles = int(op_hours * np.random.uniform(12, 25))
            prod_rate = np.round((load_pct / 100.0) * np.random.uniform(80, 120), 1)
            downtime_hrs = np.round(np.random.exponential(scale=0.5), 1)
            shift_hrs = 8
            energy_kwh = np.round((pwr * (load_pct / 100.0) * 6.0) + np.random.uniform(1, 5), 2)

            # Component Wear & Degradation propagation
            degradation_factor = (load_pct / 100.0) * (1.0 + (age / 10.0)) * 0.15
            curr_bearing = np.clip(curr_bearing - np.random.uniform(0.05, 0.4) * degradation_factor, 0, 100)
            curr_motor = np.clip(curr_motor - np.random.uniform(0.03, 0.3) * degradation_factor, 0, 100)
            curr_pump = np.clip(curr_pump - np.random.uniform(0.02, 0.25) * degradation_factor, 0, 100)
            curr_hydraulic = np.clip(curr_hydraulic - np.random.uniform(0.02, 0.25) * degradation_factor, 0, 100)
            curr_elec = np.clip(curr_elec - np.random.uniform(0.01, 0.2) * degradation_factor, 0, 100)
            curr_cooling = np.clip(curr_cooling - np.random.uniform(0.02, 0.3) * degradation_factor, 0, 100)

            # Environmental Conditions
            amb_temp = np.round(np.random.normal(22, 4), 1)
            amb_hum = np.round(np.clip(np.random.normal(45, 10), 10, 90), 1)
            dust_lvl = np.round(np.random.uniform(10, 80), 1)
            aqi = int(np.random.uniform(20, 150))
            env_noise = np.round(np.random.normal(65, 5), 1)

            # Sensors driven by Health & Load
            temp_c = np.round(40 + (100 - curr_cooling) * 0.45 + (load_pct * 0.2) + np.random.normal(0, 1.5), 1)
            vib_mm_s = np.round(0.5 + (100 - curr_bearing) * 0.08 + (load_pct * 0.02) + np.random.normal(0, 0.2), 2)
            vib_mm_s = float(np.clip(vib_mm_s, 0.1, 15.0))
            press_bar = np.round(2.0 + (100 - curr_hydraulic) * 0.1 + (load_pct * 0.05) + np.random.normal(0, 0.3), 2)
            rot_rpm = int(1200 + (load_pct * 10) - (100 - curr_motor) * 3 + np.random.normal(0, 15))
            torque_nm = np.round(50 + (load_pct * 2.5) + np.random.normal(0, 3), 1)
            voltage_v = np.round(380 + np.random.normal(0, (100 - curr_elec) * 0.15), 1)
            current_a = np.round((pwr * 1000) / (voltage_v * 1.732 * 0.85) + np.random.normal(0, 2), 1)
            power_kw = np.round((voltage_v * current_a * 1.732 * 0.85) / 1000.0, 2)
            humidity_pct = np.round(np.clip(amb_hum + np.random.normal(0, 2), 5, 95), 1)
            acoustic_db = np.round(50 + (vib_mm_s * 4.0) + np.random.normal(0, 2), 1)

            bearing_temp_c = np.round(temp_c + (100 - curr_bearing) * 0.3 + np.random.normal(0, 1), 1)
            motor_temp_c = np.round(temp_c + (100 - curr_motor) * 0.35 + np.random.normal(0, 1), 1)
            oil_temp_c = np.round(temp_c - 5 + np.random.normal(0, 1), 1)
            coolant_temp_c = np.round(temp_c - 15 + (100 - curr_cooling) * 0.2 + np.random.normal(0, 1), 1)

            oil_press_bar = np.round(press_bar * 0.8 + np.random.normal(0, 0.1), 2)
            hydr_press_bar = np.round(press_bar * 1.2 + np.random.normal(0, 0.15), 2)
            air_press_bar = np.round(6.0 + np.random.normal(0, 0.2), 2)

            # Anomaly Scores (0 - 100)
            temp_anom = np.clip((temp_c - 40) / 60.0 * 100 + np.random.normal(0, 3), 0, 100).round(1)
            vib_anom = np.clip((vib_mm_s - 0.5) / 10.0 * 100 + np.random.normal(0, 3), 0, 100).round(1)
            press_anom = np.clip(np.abs(press_bar - 7.0) / 7.0 * 100 + np.random.normal(0, 3), 0, 100).round(1)
            elec_anom = np.clip(np.abs(voltage_v - 380) / 40.0 * 100 + np.random.normal(0, 3), 0, 100).round(1)
            energy_anom = np.clip((power_kw / (pwr + 1e-5)) * 50 + np.random.normal(0, 3), 0, 100).round(1)

            # Overall Machine Health Score (Weighted average of component healths + penalty for age/maintenance)
            m_health = (
                curr_bearing * 0.25 +
                curr_motor * 0.20 +
                curr_hydraulic * 0.15 +
                curr_pump * 0.15 +
                curr_cooling * 0.15 +
                curr_elec * 0.10
            ) - (days_since_maint * 0.05)
            m_health = float(np.clip(np.round(m_health, 1), 0, 100))

            # Failure Probability Sigmoid Model
            logit = (50 - m_health) / 8.0 + (days_since_maint / 60.0) - 2.5
            fail_prob = float(np.clip(np.round((1.0 / (1.0 + np.exp(-logit))) * 100, 1), 0.1, 99.9))

            # Maintenance Priority
            if fail_prob >= 75:
                maint_priority = "Critical"
            elif fail_prob >= 50:
                maint_priority = "High"
            elif fail_prob >= 25:
                maint_priority = "Medium"
            else:
                maint_priority = "Low"

            # Failure Flag & Type Assignment
            # ~10% global failure baseline driven by high probability cases
            machine_fail = 1 if (fail_prob > 65 and np.random.rand() < 0.60) or np.random.rand() < 0.015 else 0

            if machine_fail == 1:
                comp_healths = {
                    "Bearing Failure": curr_bearing,
                    "Motor Failure": curr_motor,
                    "Overheating": curr_cooling,
                    "Electrical Failure": curr_elec,
                    "Pressure Failure": curr_hydraulic,
                    "Mechanical Failure": curr_pump
                }
                fail_type = min(comp_healths, key=comp_healths.get)
            else:
                fail_type = "No Failure"

            # Remaining Useful Life (RUL) in Hours
            rul_hours = int(np.clip((m_health / 100.0) ** 1.5 * 20000 + np.random.normal(0, 200), 10, 25000))

            # Maintenance History Metadata
            maint_count = int(base_ages[i] * 3 + np.random.poisson(lam=2))
            maint_cost = np.round(np.random.uniform(200, 5000), 2)
            last_repair_dur = np.round(np.random.exponential(scale=4.0) + 1.0, 1)
            repl_parts = np.random.randint(0, 8)
            tech_exp = np.random.randint(1, 25)
            m_type_hist = np.random.choice(maint_types)
            fail_freq = np.round(prev_fail_cnt / (age + 1e-5), 2)

            # Record Assembly
            rec = {
                # Identification
                "machine_id": m_id,
                "monitoring_id": monitoring_id,
                "timestamp": curr_timestamp.strftime("%Y-%m-%d %H:%M:%S"),
                "factory_id": fac,
                "production_line": line,

                # Machine Information
                "machine_type": m_type,
                "manufacturer": manuf,
                "model": f"MOD-{hash(m_id) % 899 + 100}",
                "installation_year": i_year,
                "machine_age": age,
                "machine_capacity": cap,
                "machine_power_kw": pwr,
                "machine_weight_kg": weight,

                # Sensor Data
                "temperature_c": temp_c,
                "vibration_mm_s": vib_mm_s,
                "pressure_bar": press_bar,
                "rotational_speed_rpm": rot_rpm,
                "torque_nm": torque_nm,
                "voltage_v": voltage_v,
                "current_a": current_a,
                "power_consumption_kw": power_kw,
                "humidity_percent": humidity_pct,
                "acoustic_level_db": acoustic_db,

                # Additional Sensors
                "bearing_temperature_c": bearing_temp_c,
                "motor_temperature_c": motor_temp_c,
                "oil_temperature_c": oil_temp_c,
                "coolant_temperature_c": coolant_temp_c,
                "oil_pressure_bar": oil_press_bar,
                "hydraulic_pressure_bar": hydr_press_bar,
                "air_pressure_bar": air_press_bar,

                # Operational Data
                "operating_hours": np.round(op_hours, 1),
                "idle_hours": idle_hrs,
                "production_cycles": prod_cycles,
                "load_percentage": np.round(load_pct, 1),
                "production_rate": prod_rate,
                "downtime_hours": downtime_hrs,
                "shift_hours": shift_hrs,
                "energy_consumption_kwh": energy_kwh,

                # Environment & Factory
                "ambient_temperature_c": amb_temp,
                "ambient_humidity_percent": amb_hum,
                "dust_level": dust_lvl,
                "air_quality_index": aqi,
                "noise_level_db": env_noise,
                "factory_shift": np.random.choice(shifts),

                # Maintenance & Failure History
                "last_maintenance_date": (curr_timestamp - timedelta(days=float(days_since_maint))).strftime("%Y-%m-%d"),
                "days_since_maintenance": np.round(days_since_maint, 1),
                "maintenance_count": maint_count,
                "maintenance_cost": maint_cost,
                "last_repair_duration_hours": last_repair_dur,
                "replacement_parts_count": repl_parts,
                "technician_experience_years": tech_exp,
                "maintenance_type": m_type_hist,
                "previous_failure_count": prev_fail_cnt,
                "days_since_previous_failure": np.round(days_since_prev_fail, 1),
                "failure_frequency": fail_freq,

                # Component Health
                "bearing_health": np.round(curr_bearing, 1),
                "motor_health": np.round(curr_motor, 1),
                "pump_health": np.round(curr_pump, 1),
                "hydraulic_health": np.round(curr_hydraulic, 1),
                "electrical_health": np.round(curr_elec, 1),
                "cooling_system_health": np.round(curr_cooling, 1),

                # Sensor Anomaly Scores
                "temperature_anomaly_score": temp_anom,
                "vibration_anomaly_score": vib_anom,
                "pressure_anomaly_score": press_anom,
                "electrical_anomaly_score": elec_anom,
                "energy_anomaly_score": energy_anom,

                # Health & Risk Targets
                "machine_health_score": m_health,
                "failure_probability": fail_prob,
                "maintenance_priority": maint_priority,

                # Primary Targets
                "remaining_useful_life_hours": rul_hours,
                "failure_type": fail_type,
                "machine_failure": machine_fail
            }
            data_list.append(rec)

    df = pd.DataFrame(data_list)
    return df

if __name__ == "__main__":
    df = generate_smart_manufacturing_dataset(num_machines=5000, records_per_machine=20)
    
    print("\nDataset Generation Complete!")
    print(f"Shape: {df.shape[0]:,} rows × {df.shape[1]} columns")
    print(f"Failure Distribution:\n{df['machine_failure'].value_counts(normalize=True).round(3)}")
    print(f"\nFailure Types Breakdown:\n{df['failure_type'].value_counts()}")
    
    # Save to CSV
    output_filename = "ai_smart_manufacturing_predictive_maintenance.csv"
    df.to_csv(output_filename, index=False)
    print(f"\nDataset successfully saved to '{output_filename}'")
