# Report points

## Problem Analysis
The project monitors worker safety, equipment usage, restricted areas and environmental hazards using wearable devices, surveillance cameras and IoT sensors.

## Functional Requirements
- Monitor workers.
- Monitor environmental conditions.
- Detect unsafe equipment usage.
- Detect restricted-area entry.
- Detect missing safety helmets.
- Calculate a simple accident-risk score.
- Display alerts to supervisors.
- Support health checking and container deployment.

## Expected Outcomes
- Reduced workplace accidents.
- Improved compliance.
- Enhanced worker safety.
- Faster emergency response.

## Docker Benefits
Docker gives the application a consistent environment and makes deployment easier.

## Limitations
This is an academic prototype. Sensor and camera events are simulated rather than connected to real hardware or computer-vision models.

## Future Improvements
- Connect real ESP32/IoT sensors.
- Add CCTV object detection using a trained computer-vision model.
- Add worker wearable GPS/heart-rate/fall sensors.
- Store alerts in PostgreSQL.
- Add authentication and role-based access.
- Send SMS/email/app notifications.
- Generate PDF compliance reports.
