import logging
from requests.exceptions import Timeout, ConnectionError, RequestException
from influxdb import InfluxDBClient
from influxdb.exceptions import InfluxDBServerError, InfluxDBClientError

INFLUXDB_ADDRESS = 'localhost'
INFLUXDB_USER = 'openhab'
INFLUXDB_PASSWORD = 'X9ZYVbLG3uGqqyiUsDWj'
INFLUXDB_DATABASE = 'openhab'

influxdb_client = InfluxDBClient(INFLUXDB_ADDRESS, 8086, INFLUXDB_USER, INFLUXDB_PASSWORD, None, timeout=30)

def init_influx():
    influxdb_client.switch_database(INFLUXDB_DATABASE)


def save_measurement(measurement, name, value):
    json_body = [
        {
            'measurement': measurement,
            'tags': {
                'name': name
            },
            'fields': {
                'value': value
            }
        }
    ]
    try:
        influxdb_client.write_points(json_body)
    except (Timeout, ConnectionError, InfluxDBServerError) as e:
        logging.warning(f"InfluxDB timeout/connection error, skipping save for {measurement} ({name}): {e}")
    except (InfluxDBClientError, RequestException) as e:
        logging.error(f"InfluxDB write failed, skipping save for {measurement} ({name}): {e}")

