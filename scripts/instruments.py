# -*- coding: utf-8 -*-
import os
import math
import netCDF4
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime, timedelta, timezone
from general.functions import GenericInstrument


class Meteostation(GenericInstrument):
    def __init__(self, *args, **kwargs):
        super(Meteostation, self).__init__(*args, **kwargs)
        self.general_attributes = {
            "institution": "UNIL",
            "source": "UNIL Meteostation",
            "conventions": "CF 1.7",
            "comment": "Data from the Meteostation on UNIL Campus",
            "title": "UNIL Meteostation"
        }
        self.dimensions = {
            'time': {'dim_name': 'time', 'dim_size': None}
        }
        self.variables = {
            'time': {'var_name': 'time', 'dim': ('time',), 'unit': 'seconds since 1970-01-01 00:00:00',
                     'long_name': 'time'},
            'AirTC': {'var_name': 'AirTC', 'dim': ('time',), 'unit': 'degC', 'long_name': 'air_temperature'},
            'TMin': {'var_name': 'TMin', 'dim': ('time',), 'unit': 'degC', 'long_name': 'min_air_temperature'},
            'TMax': {'var_name': 'TMax', 'dim': ('time',), 'unit': 'degC', 'long_name': 'max_air_temperature'},
            'RH': {'var_name': 'RH', 'dim': ('time',), 'unit': '%', 'long_name': 'relative_humidity'},
            'BP': {'var_name': 'BP', 'dim': ('time',), 'unit': 'mbar', 'long_name': 'barometric_pressure'},
            'VP': {'var_name': 'VP', 'dim': ('time',), 'unit': 'mbar', 'long_name': 'vapour_pressure'},
            'Slrw': {'var_name': 'Slrw', 'dim': ('time',), 'unit': 'W m-2', 'long_name': 'solar_flux_density'},
            'Slrm': {'var_name': 'Slrm', 'dim': ('time',), 'unit': 'MJ m-2', 'long_name': 'total_solar_flux'},
            'Rain': {'var_name': 'Rain', 'dim': ('time',), 'unit': 'mm', 'long_name': 'precipitation_depth'},
            'WS': {'var_name': 'WS', 'dim': ('time',), 'unit': 'm s-1', 'long_name': 'wind_speed'},
            'WindGust': {'var_name': 'WindGust', 'dim': ('time',), 'unit': 'm/s', 'long_name': 'wind_gust'},
            'WindDir': {'var_name': 'WindDir', 'dim': ('time',), 'unit': 'deg', 'long_name': 'wind_direction'},
            'Strikes': {'var_name': 'Strikes', 'dim': ('time',), 'unit': '', 'long_name': 'lightning_strike_count'},
            'StrikesDist': {'var_name': 'StrikesDist', 'dim': ('time',), 'unit': 'km', 'long_name': 'lightning_strike_distance'}
        }

    def read_data(self, file):
        self.log.info("Reading data from {}".format(file), 1)
        try:
            df = pd.read_csv(file, header=None, low_memory=False)
            df.columns = ["time", "Record", "AirTC", "TMin", "TMax", "RH", "BP", "VP", "Slrw", "Slrm", "Rain", "PrecEC", "WS", "WindGust", "WindDir", "Strikes", "StrikesDist"]
            df["time"] = df["time"].apply(
                lambda x: datetime.timestamp(datetime.strptime(x, '%Y-%m-%d %H:%M:%S').replace(tzinfo=timezone.utc)))
            df.sort_values(by=['time'])
            for variable in self.variables:
                self.data[variable] = np.array(df[variable])
        except Exception as e:
            self.log.info("Failed to read data from {}".format(file), indent=1)
            raise e
        return True

class Soil(GenericInstrument):
    def __init__(self, *args, **kwargs):
        super(Soil, self).__init__(*args, **kwargs)
        self.general_attributes = {
            "institution": "UNIL",
            "source": "UNIL Soil Measurement Station",
            "conventions": "CF 1.7",
            "comment": "Data from the soil measurement station on UNIL Campus",
            "title": "UNIL Soil Measurement Station"
        }
        self.dimensions = {
            'time': {'dim_name': 'time', 'dim_size': None}
        }
        self.variables = {
            'time': {'var_name': 'time', 'dim': ('time',), 'unit': 'seconds since 1970-01-01 00:00:00',
                     'long_name': 'time'},
            'SMTA15M': {'var_name': 'SMTA15M', 'dim': ('time',), 'unit': 'm3/m3', 'long_name': 'volumetric_water_content_A_15cm'},
            'SMTB15M': {'var_name': 'SMTB15M', 'dim': ('time',), 'unit': 'm3/m3', 'long_name': 'volumetric_water_content_B_15cm'},
            'SMTA30M': {'var_name': 'SMTA30M', 'dim': ('time',), 'unit': 'm3/m3', 'long_name': 'volumetric_water_content_A_30cm'},
            'SMTB30M': {'var_name': 'SMTB30M', 'dim': ('time',), 'unit': 'm3/m3', 'long_name': 'volumetric_water_content_B_30cm'},
            'SMTA60M': {'var_name': 'SMTA60M', 'dim': ('time',), 'unit': 'm3/m3', 'long_name': 'volumetric_water_content_A_60cm'},
            'SMTB60M': {'var_name': 'SMTB60M', 'dim': ('time',), 'unit': 'm3/m3', 'long_name': 'volumetric_water_content_B_60cm'},
            'SMTA15T': {'var_name': 'SMTA15T', 'dim': ('time',), 'unit': 'degC', 'long_name': 'soil_temperature_A_15cm'},
            'SMTB15T': {'var_name': 'SMTB15T', 'dim': ('time',), 'unit': 'degC', 'long_name': 'soil_temperature_B_15cm'},
            'SMTA30T': {'var_name': 'SMTA30T', 'dim': ('time',), 'unit': 'degC', 'long_name': 'soil_temperature_A_30cm'},
            'SMTB30T': {'var_name': 'SMTB30T', 'dim': ('time',), 'unit': 'degC', 'long_name': 'soil_temperature_B_30cm'},
            'SMTA60T': {'var_name': 'SMTA60T', 'dim': ('time',), 'unit': 'degC', 'long_name': 'soil_temperature_A_60cm'},
            'SMTB60T': {'var_name': 'SMTB60T', 'dim': ('time',), 'unit': 'degC', 'long_name': 'soil_temperature_B_60cm'},
            'SWPA15P': {'var_name': 'SWPA15P', 'dim': ('time',), 'unit': 'kPa', 'long_name': 'soil_water_potential_A_15cm'},
            'SWPB15P': {'var_name': 'SWPB15P', 'dim': ('time',), 'unit': 'kPa', 'long_name': 'soil_water_potential_B_15cm'},
            'SWPA30P': {'var_name': 'SWPA30P', 'dim': ('time',), 'unit': 'kPa', 'long_name': 'soil_water_potential_A_30cm'},
            'SWPB30P': {'var_name': 'SWPB30P', 'dim': ('time',), 'unit': 'kPa', 'long_name': 'soil_water_potential_B_30cm'},
            'SWPA60P': {'var_name': 'SWPA60P', 'dim': ('time',), 'unit': 'kPa', 'long_name': 'soil_water_potential_A_60cm'},
            'SWPB60P': {'var_name': 'SWPB60P', 'dim': ('time',), 'unit': 'kPa', 'long_name': 'soil_water_potential_B_60cm'}
        }

    def read_data(self, file):
        self.log.info("Reading data from {}".format(file), 1)
        try:
            df = pd.read_csv(file, header=None, low_memory=False)
            df.columns = ["time", "RECORD", "SMTA15M", "SMTA15T", "SMTB15M", "SMTB15T", "SMTA30M", "SMTA30T", "SMTB30M", "SMTB30T", "SMTA60M", "SMTA60T", "SMTB60M", "SMTB60T", "SWPA15P", "SWPA15T", "SWPB15P", "SWPB15T", "SWPA30P", "SWPA30T", "SWPB30P", "SWPB30T", "SWPA60P", "SWPA60T", "SWPB60P", "SWPB60T"]
            df["time"] = df["time"].apply(
                lambda x: datetime.timestamp(datetime.strptime(x, '%Y-%m-%d %H:%M:%S').replace(tzinfo=timezone.utc)))
            for col in df.columns:
                if col[-1] == "M":
                    df[col] =  - 0.6956 + 3.979e-04 * df[col]
            df.sort_values(by=['time'])
            for variable in self.variables:
                self.data[variable] = np.array(df[variable])
        except Exception as e:
            self.log.info("Failed to read data from {}".format(file), indent=1)
            raise e
        return True
