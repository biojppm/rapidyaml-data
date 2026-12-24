## parse benchmark: style_maps_flow_outer1000_inner100

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_maps_flow_outer1000_inner100-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_maps_flow_outer1000_inner100-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: style_maps_flow_outer1000_inner100

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_maps_flow_outer1000_inner100-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_maps_flow_outer1000_inner100-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_flow_outer1000_inner100: MB/s](./ryml-bm-parse-style_maps_flow_outer1000_inner100-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-style_maps_flow_outer1000_inner100-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_flow_outer1000_inner100: CPU time](./ryml-bm-parse-style_maps_flow_outer1000_inner100-cmp-cpu_time_ms.png)](./ryml-bm-parse-style_maps_flow_outer1000_inner100-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                      parse benchmark: style_maps_flow_outer1000_inner100                       |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  120.09 |  32.63x | 3163.15% |          6.52 |       0.03x |     -96.94% |
| ryml.ievt_noresize  |  137.90 |  37.47x | 3647.24% |          5.68 |       0.03x |     -97.33% |
| ryml.tree           |  123.57 |  33.58x | 3257.77% |          6.34 |       0.03x |     -97.02% |
| libyaml_arena       |   25.28 |   6.87x |  586.89% |         30.98 |       0.15x |     -85.44% |
| libyaml_arena_reuse |   26.84 |   7.29x |  629.32% |         29.17 |       0.14x |     -86.29% |
| libfyaml_arena      |    4.01 |   1.09x |    8.97% |        195.26 |       0.92x |      -8.23% |
| yamlcpp_arena       |    3.68 |   1.00x |    0.00% |        212.77 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

