SCENARIOS = [
    {
        "name": "Diagnosed Flying Scenario",
        "explanation": "The drone is operating in a diagnosed critical flying condition where altitude has dropped below 100 meters while experiencing high vibration levels above 0.63. This combination indicates potential mechanical issues or dangerous flight conditions. The system detects that battery level (b) is above 10% and there's a positive time differential (dt > 0), suggesting the drone is still capable of maneuvering. The goal is to achieve a stable condition where the time differential change (delta_dt) reaches at least 10 and altitude recovers to 100 meters or higher, indicating successful recovery from the critical state.",
        "metrics_glossary": {
            "h": "Current altitude in meters above ground level",
            "vibration": "Vibration amplitude measured in g-force units, indicating mechanical stability",
            "b": "Battery remaining charge percentage",
            "dt": "Time differential since last control input in seconds",
            "delta_dt": "Change in time differential, representing control response effectiveness"
        },
        "given": "h < 100 AND vibration >= 0.63",
        "when": "b > 10 AND dt > 0",
        "do": "-",
        "then": "delta_dt >= 10 AND h >= 100"
    },
    {
        "name": "Heavy Rain Ingress",
        "explanation": "During a routine urban mission, the drone encounters unexpected heavy rain not forecasted. Water begins to infiltrate the motors and sensors, causing electrical current spikes and abnormal heating. The monitoring system detects these anomalies and, to prevent permanent damage or short circuits, decides to land immediately at the safest location within the operational area, shutting down motors to protect the equipment.",
        "metrics_glossary": {
            "humidity": "Relative humidity percentage measured by onboard hygrometer",
            "precipitation_rate": "Rainfall intensity in millimeters per hour detected by rain sensor",
            "motor_current_spike": "Sudden increase in motor electrical current draw above normal operating range, measured in amperes",
            "battery_temp_delta": "Rate of temperature change in battery cells measured in degrees Celsius per second"
        },
        "given": "humidity > 85 AND precipitation_rate > 5",
        "when": "motor_current_spike > 1.2 AND battery_temp_delta > 3",
        "do": "-",
        "then": "land_immediately AND motors_off"
    },
    {
        "name": "GPS Spoofing Detected",
        "explanation": "The drone is executing an aerial mapping mission when the navigation system detects severe inconsistencies between GPS data and inertial sensors (IMU). Suddenly, the reported GPS position jumps 50 meters while IMU indicates steady movement. This suggests a spoofing attack where someone is injecting false GPS signals to hijack the drone's navigation. The system immediately abandons GPS reliance, switches to vision-based navigation, and initiates emergency landing while alerting the ground station of the security breach.",
        "metrics_glossary": {
            "gnss_confidence": "Confidence score (0-1) of Global Navigation Satellite System signal reliability based on signal quality and satellite count",
            "position_jump": "Sudden change in reported position between consecutive GPS readings in meters",
            "imu_velocity": "Velocity calculated by Inertial Measurement Unit using accelerometer and gyroscope data in meters per second",
            "gnss_velocity": "Velocity derived from GPS/GNSS Doppler shift measurements in meters per second"
        },
        "given": "gnss_confidence < 0.3 AND position_jump > 50",
        "when": "imu_velocity != gnss_velocity",
        "do": "-",
        "then": "switch_to_vision_landing AND alert_ground_station"
    },
    {
        "name": "Propeller Strike",
        "explanation": "While flying through a wooded area, the drone's propeller strikes a tree branch or bird. The impact causes severe imbalance, with one motor showing RPM deviation above 15% and unusual vibration frequencies. The flight controller detects uncommanded yaw movement as the drone struggles to maintain stability. To prevent complete loss of control and crash, the system reduces throttle immediately and attempts an autorotation-like descent to minimize damage upon impact.",
        "metrics_glossary": {
            "motor_rpm_deviation": "Percentage difference between individual motor RPM and the expected RPM based on throttle command",
            "vibration_freq_peak": "Dominant vibration frequency in Hertz, indicating mechanical resonance or imbalance",
            "yaw_rate_uncommanded": "Rotation rate around vertical axis in degrees per second that occurs without pilot or autopilot command"
        },
        "given": "motor_rpm_deviation > 15% AND vibration_freq_peak > 200",
        "when": "yaw_rate_uncommanded > 30",
        "do": "-",
        "then": "reduce_throttle_immediate AND attempt_autorotation"
    },
    {
        "name": "Sensor Heater Failure in Icing Conditions",
        "explanation": "The drone is operating at high altitude where temperatures drop below -5°C. Icing conditions are present, but the pitot tube heater fails unexpectedly (current draw below 0.1A). Without heater functionality, ice begins forming on critical sensors, causing airspeed data to become unreliable. The IMU temperature also starts dropping rapidly. The drone detects this dangerous condition and immediately descends below the freezing level to prevent further ice accumulation, switching to alternative airspeed estimation methods for safe navigation.",
        "metrics_glossary": {
            "temp": "External air temperature measured in degrees Celsius",
            "pitot_heat_current": "Electrical current draw of pitot tube heating element in amperes",
            "airspeed_data_stale": "Boolean flag indicating airspeed data hasn't been updated within expected timeframe",
            "imu_temp_drop": "Rate of temperature decrease in IMU sensors measured in degrees Celsius per second"
        },
        "given": "temp < -5 AND pitot_heat_current < 0.1",
        "when": "airspeed_data_stale OR imu_temp_drop > 2",
        "do": "-",
        "then": "descend_below_icing_alt AND enable_alternative_airspeed_estimation"
    },
    {
        "name": "Unauthorized Payload Release",
        "explanation": "During a critical cargo delivery mission, the system detects that the payload latch has been opened without command authorization. The drone's weight suddenly decreases below expected threshold while altitude change rate increases abnormally. This could indicate mechanical failure, sabotage, or accidental release. The drone immediately enters failsafe mode, logs all sensor data for forensic analysis, and initiates emergency landing to secure the remaining cargo and enable investigation of the incident.",
        "metrics_glossary": {
            "payload_latch_state": "Current state of payload release mechanism (open/closed/commanded)",
            "commanded": "Expected latch state based on flight plan and pilot commands",
            "flight_mode": "Current autonomous flight mode (PAYLOAD_MODE, AUTO, MANUAL, etc.)",
            "altitude_change_rate": "Vertical speed in meters per second",
            "weight": "Estimated drone weight based on motor current and thrust, measured in kilograms",
            "expected_weight": "Expected drone weight including payload before takeoff in kilograms",
            "threshold": "Weight tolerance margin for detecting payload changes in kilograms"
        },
        "given": "payload_latch_state != commanded AND flight_mode != PAYLOAD_MODE",
        "when": "altitude_change_rate > 5 AND weight < expected_weight - threshold",
        "do": "-",
        "then": "enter_failsafe_landing AND log_forensic_data"
    },
    {
        "name": "Unexpected Geofence Breach",
        "explanation": "The drone is operating within its authorized airspace when it suddenly crosses the geofence boundary without any command to do so. The geofence system is armed, but position data shows the drone outside the permitted zone. This anomaly could result from GPS malfunction, sensor drift, or a navigation system failure. The autopilot overrides current mission objectives and executes emergency return-to-home protocol to bring the drone back to safe airspace.",
        "metrics_glossary": {
            "position_outside_geofence": "Boolean flag indicating drone coordinates are outside predefined authorized flight area",
            "geofence_armed": "Boolean indicating geofence enforcement system is active",
            "control_mode": "Current autopilot control mode (AUTO, GUIDED, LOITER, etc.)",
            "not_commanded_breach": "Boolean flag indicating geofence violation was not part of mission plan or manual command"
        },
        "given": "position_outside_geofence AND geofence_armed = true",
        "when": "control_mode = AUTO AND not_commanded_breach",
        "do": "-",
        "then": "override_autopilot AND return_to_home_emergency"
    },
    {
        "name": "Radio Link Hijack Attempt",
        "explanation": "While in autonomous mission mode, the radio receiver detects a powerful signal with unusual frame patterns that don't match the expected encryption protocol. Multiple control surface mismatches are logged within seconds, suggesting someone is attempting to hijack the drone's control link. The system recognizes this as a potential security threat, immediately ignores all RC inputs, switches to a predefined emergency route, and notifies the ground station of the intrusion attempt.",
        "metrics_glossary": {
            "rc_rssi": "Received Signal Strength Indicator for RC link in decibels relative to milliwatt (dBm)",
            "rc_frame_counter": "Sequential counter in RC protocol packets to detect packet loss or replay attacks",
            "expected": "Expected frame counter value based on previous valid packets",
            "control_surface_mismatch": "Number of times actuator commands don't match expected behavior based on flight mode"
        },
        "given": "rc_rssi > -40 dBm AND rc_frame_counter != expected",
        "when": "control_surface_mismatch > 3 events",
        "do": "-",
        "then": "ignore_rc_inputs AND switch_to_predefined_emergency_route"
    },
    {
        "name": "Battery Thermal Runaway",
        "explanation": "During high-load operation, one of the battery cells begins to overheat rapidly. Temperature sensors show a cell exceeding safe limits with accelerating temperature rise (thermal runaway condition). This dangerous situation can lead to fire or explosion if not addressed immediately. The drone executes emergency descent protocol, prioritizes landing within 30 seconds regardless of location, and triggers battery venting procedures to prevent catastrophic failure.",
        "metrics_glossary": {
            "battery_cell_temp": "Temperature of individual battery cells in degrees Celsius",
            "temp_rate": "Rate of temperature increase in degrees Celsius per second",
            "cell_voltage_deviation": "Voltage difference between highest and lowest battery cells in volts"
        },
        "given": "battery_cell_temp > 65 AND temp_rate > 5_per_second",
        "when": "cell_voltage_deviation > 0.3V",
        "do": "-",
        "then": "emergency_descent_30s AND activate_battery_venting"
    },
    {
        "name": "Vision System Obstruction",
        "explanation": "The drone is navigating through GPS-denied environment using visual odometry when suddenly all camera feeds become obstructed. This could be due to lens fogging, dirt accumulation, or external obstruction. Without visual input, the drone loses its primary navigation reference in a GPS-denied zone. The system detects the obstruction, halts forward movement, and attempts to ascend to recover GPS signal or executes failsafe hover until manual intervention is possible.",
        "metrics_glossary": {
            "gps_fix": "Boolean indicating whether GPS has valid position lock",
            "optical_flow_confidence": "Confidence score (0-1) of optical flow sensor data quality",
            "camera_obstruction_detected": "Boolean flag indicating camera lens obstruction detected via image analysis",
            "stereo_disparity": "Pixel displacement between left and right stereo camera images, used for depth perception"
        },
        "given": "gps_fix = false AND optical_flow_confidence < 0.2",
        "when": "camera_obstruction_detected = true AND stereo_disparity = 0",
        "do": "-",
        "then": "halt_movement AND ascend_to_gps_recovery OR enter_failsafe_hover"
    },
    {
        "name": "Wind Gust Exceeds Control Authority",
        "explanation": "The drone encounters sudden severe wind gusts exceeding its maximum control authority. Despite full motor thrust and control surface deflection, the drone cannot maintain position and begins drifting rapidly. The IMU reports attitude angles approaching limits while ground speed exceeds safe thresholds. The system recognizes it cannot overcome the environmental condition and transitions to wind-adaptive mode, allowing controlled drift while maintaining stability until reaching calmer air or executing landing in the drift direction.",
        "metrics_glossary": {
            "wind_speed": "Current wind speed measured in meters per second",
            "max_control_speed": "Maximum wind speed drone can compensate for based on design specifications in meters per second",
            "motor_thrust": "Current motor thrust output as percentage of maximum",
            "ground_speed": "Drone speed relative to ground in meters per second",
            "attitude_angles": "Drone orientation angles (roll, pitch) in degrees from level"
        },
        "given": "wind_speed > max_control_speed AND motor_thrust = max",
        "when": "ground_speed > 15 AND attitude_angles > safe_limits",
        "do": "-",
        "then": "enter_wind_adaptive_mode AND execute_controlled_descent"
    }
]