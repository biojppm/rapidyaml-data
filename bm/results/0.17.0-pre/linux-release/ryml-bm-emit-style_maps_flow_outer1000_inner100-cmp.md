## emit benchmark: style_maps_flow_outer1000_inner100

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_maps_flow_outer1000_inner100-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_maps_flow_outer1000_inner100-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_maps_flow_outer1000_inner100

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_maps_flow_outer1000_inner100-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_maps_flow_outer1000_inner100-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_flow_outer1000_inner100: MB/s](./ryml-bm-emit-style_maps_flow_outer1000_inner100-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-style_maps_flow_outer1000_inner100-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_flow_outer1000_inner100: CPU time](./ryml-bm-emit-style_maps_flow_outer1000_inner100-cmp-cpu_time_ms.png)](./ryml-bm-emit-style_maps_flow_outer1000_inner100-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                      emit benchmark: style_maps_flow_outer1000_inner100                      |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  285.16 |  57.67x | 5666.98% |          2.75 |       0.02x |     -98.27% |
| ryml.tree         |  391.65 |  79.20x | 7820.40% |          2.00 |       0.01x |     -98.74% |
| fyaml_str_reserve |   28.72 |   5.81x |  480.83% |         27.26 |       0.17x |     -82.78% |
| fyaml_str         |   28.62 |   5.79x |  478.78% |         27.36 |       0.17x |     -82.72% |
| fyaml_ostream     |   25.11 |   5.08x |  407.72% |         31.19 |       0.20x |     -80.30% |
| yamlcpp_          |    4.94 |   1.00x |    0.00% |        158.35 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

