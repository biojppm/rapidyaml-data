## emit benchmark: style_maps_flow_outer1000_inner10_json

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_maps_flow_outer1000_inner10_json-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_maps_flow_outer1000_inner10_json-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_maps_flow_outer1000_inner10_json

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_maps_flow_outer1000_inner10_json-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_maps_flow_outer1000_inner10_json-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_flow_outer1000_inner10_json: MB/s](./ryml-bm-emit-style_maps_flow_outer1000_inner10_json-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-style_maps_flow_outer1000_inner10_json-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_flow_outer1000_inner10_json: CPU time](./ryml-bm-emit-style_maps_flow_outer1000_inner10_json-cmp-cpu_time_ms.png)](./ryml-bm-emit-style_maps_flow_outer1000_inner10_json-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                    emit benchmark: style_maps_flow_outer1000_inner10_json                    |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  256.82 |  45.79x | 4479.15% |          0.28 |       0.02x |     -97.82% |
| ryml.tree         |  342.73 |  61.11x | 6010.85% |          0.21 |       0.02x |     -98.36% |
| fyaml_str_reserve |   38.40 |   6.85x |  584.71% |          1.90 |       0.15x |     -85.40% |
| fyaml_str         |   38.42 |   6.85x |  585.02% |          1.90 |       0.15x |     -85.40% |
| fyaml_ostream     |   31.70 |   5.65x |  465.13% |          2.30 |       0.18x |     -82.30% |
| yamlcpp_          |    5.61 |   1.00x |    0.00% |         13.00 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

