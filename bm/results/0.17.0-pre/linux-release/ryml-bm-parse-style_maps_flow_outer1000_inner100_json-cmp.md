## parse benchmark: style_maps_flow_outer1000_inner100_json

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_maps_flow_outer1000_inner100_json-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_maps_flow_outer1000_inner100_json-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: style_maps_flow_outer1000_inner100_json

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_maps_flow_outer1000_inner100_json-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_maps_flow_outer1000_inner100_json-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_flow_outer1000_inner100_json: MB/s](./ryml-bm-parse-style_maps_flow_outer1000_inner100_json-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-style_maps_flow_outer1000_inner100_json-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_flow_outer1000_inner100_json: CPU time](./ryml-bm-parse-style_maps_flow_outer1000_inner100_json-cmp-cpu_time_ms.png)](./ryml-bm-parse-style_maps_flow_outer1000_inner100_json-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                    parse benchmark: style_maps_flow_outer1000_inner100_json                    |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  119.49 |  32.81x | 3180.73% |          6.55 |       0.03x |     -96.95% |
| ryml.ievt_noresize  |  138.11 |  37.92x | 3691.80% |          5.67 |       0.03x |     -97.36% |
| ryml.tree           |  123.57 |  33.93x | 3292.64% |          6.34 |       0.03x |     -97.05% |
| libyaml_arena       |   24.30 |   6.67x |  567.07% |         32.23 |       0.15x |     -85.01% |
| libyaml_arena_reuse |   25.61 |   7.03x |  603.23% |         30.57 |       0.14x |     -85.78% |
| libfyaml_arena      |    4.01 |   1.10x |   10.10% |        195.26 |       0.91x |      -9.17% |
| yamlcpp_arena       |    3.64 |   1.00x |    0.00% |        214.98 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

