## parse benchmark: style_maps_flow_outer1000_inner1000_json

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_maps_flow_outer1000_inner1000_json-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_maps_flow_outer1000_inner1000_json-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: style_maps_flow_outer1000_inner1000_json

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_maps_flow_outer1000_inner1000_json-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_maps_flow_outer1000_inner1000_json-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_flow_outer1000_inner1000_json: MB/s](./ryml-bm-parse-style_maps_flow_outer1000_inner1000_json-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-style_maps_flow_outer1000_inner1000_json-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_flow_outer1000_inner1000_json: CPU time](./ryml-bm-parse-style_maps_flow_outer1000_inner1000_json-cmp-cpu_time_ms.png)](./ryml-bm-parse-style_maps_flow_outer1000_inner1000_json-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                   parse benchmark: style_maps_flow_outer1000_inner1000_json                    |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  113.00 |  30.86x | 2986.50% |         77.74 |       0.03x |     -96.76% |
| ryml.ievt_noresize  |  150.82 |  41.20x | 4019.67% |         58.24 |       0.02x |     -97.57% |
| ryml.tree           |  134.02 |  36.61x | 3560.75% |         65.54 |       0.03x |     -97.27% |
| libyaml_arena       |   24.95 |   6.82x |  581.51% |        352.05 |       0.15x |     -85.33% |
| libyaml_arena_reuse |   33.00 |   9.01x |  801.31% |        266.20 |       0.11x |     -88.91% |
| libfyaml_arena      |    0.61 |   0.17x |  -83.38% |      14433.41 |       6.02x |     501.57% |
| yamlcpp_arena       |    3.66 |   1.00x |    0.00% |       2399.30 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

