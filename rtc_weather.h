#pragma once
#include <esp_attr.h>

struct RtcWeatherCache {
  bool valid;
  bool bat_valid;      // <-- Ajout : indique si une tension RTC existe déjà
  float bat_voltage;   // <-- Ajout : dernière tension filtrée mémorisée
  float cur_temp, cur_feels_like, cur_wind, cur_precip;
  int cur_code, cur_humidity, cur_pressure, cur_wind_deg;
  bool cur_is_night;
  int last_hour, last_min;
  float fc12_temps[4], fc12_precips[4];
  int fc12_codes[4], fc12_pops[4], fc12_hours[4];
  float fc4_temps[4], fc4_precips[4];
  int fc4_codes[4], fc4_pops[4], fc4_hours[4];
  float fcd_tmin[4], fcd_tmax[4], fcd_precips[4];
  int fcd_codes[4], fcd_pops[4], fcd_wdays[4];
};

RTC_DATA_ATTR static RtcWeatherCache rtc_weather = {};
