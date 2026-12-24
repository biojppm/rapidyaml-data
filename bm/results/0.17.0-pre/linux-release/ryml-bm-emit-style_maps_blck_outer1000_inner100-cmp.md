## emit benchmark: style_maps_blck_outer1000_inner100

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_maps_blck_outer1000_inner100-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_maps_blck_outer1000_inner100-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_maps_blck_outer1000_inner100

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_maps_blck_outer1000_inner100-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_maps_blck_outer1000_inner100-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_blck_outer1000_inner100: MB/s](./ryml-bm-emit-style_maps_blck_outer1000_inner100-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-style_maps_blck_outer1000_inner100-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_blck_outer1000_inner100: CPU time](./ryml-bm-emit-style_maps_blck_outer1000_inner100-cmp-cpu_time_ms.png)](./ryml-bm-emit-style_maps_blck_outer1000_inner100-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                      emit benchmark: style_maps_blck_outer1000_inner100                      |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  360.65 |  50.94x | 4994.31% |          2.71 |       0.02x |     -98.04% |
| ryml.tree         |  445.60 |  62.94x | 6194.17% |          2.20 |       0.02x |     -98.41% |
| fyaml_str_reserve |   30.06 |   4.25x |  324.61% |         32.57 |       0.24x |     -76.45% |
| fyaml_str         |   28.85 |   4.08x |  307.53% |         33.93 |       0.25x |     -75.46% |
| fyaml_ostream     |   28.02 |   3.96x |  295.75% |         34.94 |       0.25x |     -74.73% |
| yamlcpp_          |    7.08 |   1.00x |    0.00% |        138.29 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

