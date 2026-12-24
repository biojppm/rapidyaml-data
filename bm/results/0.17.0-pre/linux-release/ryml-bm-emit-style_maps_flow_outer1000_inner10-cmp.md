## emit benchmark: style_maps_flow_outer1000_inner10

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_maps_flow_outer1000_inner10-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_maps_flow_outer1000_inner10-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_maps_flow_outer1000_inner10

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_maps_flow_outer1000_inner10-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_maps_flow_outer1000_inner10-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_flow_outer1000_inner10: MB/s](./ryml-bm-emit-style_maps_flow_outer1000_inner10-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-style_maps_flow_outer1000_inner10-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_flow_outer1000_inner10: CPU time](./ryml-bm-emit-style_maps_flow_outer1000_inner10-cmp-cpu_time_ms.png)](./ryml-bm-emit-style_maps_flow_outer1000_inner10-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                      emit benchmark: style_maps_flow_outer1000_inner10                       |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  256.43 |  44.20x | 4320.22% |          0.28 |       0.02x |     -97.74% |
| ryml.tree         |  339.62 |  58.54x | 5754.29% |          0.21 |       0.02x |     -98.29% |
| fyaml_str_reserve |   38.24 |   6.59x |  559.23% |          1.91 |       0.15x |     -84.83% |
| fyaml_str         |   38.20 |   6.58x |  558.42% |          1.91 |       0.15x |     -84.81% |
| fyaml_ostream     |   31.76 |   5.47x |  447.41% |          2.30 |       0.18x |     -81.73% |
| yamlcpp_          |    5.80 |   1.00x |    0.00% |         12.57 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

