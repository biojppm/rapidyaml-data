## parse benchmark: style_maps_flow_outer1000_inner1000

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_maps_flow_outer1000_inner1000-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_maps_flow_outer1000_inner1000-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: style_maps_flow_outer1000_inner1000

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_maps_flow_outer1000_inner1000-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_maps_flow_outer1000_inner1000-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_flow_outer1000_inner1000: MB/s](./ryml-bm-parse-style_maps_flow_outer1000_inner1000-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-style_maps_flow_outer1000_inner1000-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_flow_outer1000_inner1000: CPU time](./ryml-bm-parse-style_maps_flow_outer1000_inner1000-cmp-cpu_time_ms.png)](./ryml-bm-parse-style_maps_flow_outer1000_inner1000-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                      parse benchmark: style_maps_flow_outer1000_inner1000                      |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  113.12 |  29.79x | 2879.31% |         77.65 |       0.03x |     -96.64% |
| ryml.ievt_noresize  |  150.97 |  39.76x | 3876.11% |         58.18 |       0.03x |     -97.48% |
| ryml.tree           |  134.52 |  35.43x | 3442.98% |         65.30 |       0.03x |     -97.18% |
| libyaml_arena       |   26.21 |   6.90x |  590.29% |        335.14 |       0.14x |     -85.51% |
| libyaml_arena_reuse |   33.99 |   8.95x |  795.10% |        258.46 |       0.11x |     -88.83% |
| libfyaml_arena      |    0.61 |   0.16x |  -83.96% |      14425.50 |       6.24x |     523.54% |
| yamlcpp_arena       |    3.80 |   1.00x |    0.00% |       2313.47 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

