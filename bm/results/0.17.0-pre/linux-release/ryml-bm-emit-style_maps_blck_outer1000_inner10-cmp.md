## emit benchmark: style_maps_blck_outer1000_inner10

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_maps_blck_outer1000_inner10-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_maps_blck_outer1000_inner10-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_maps_blck_outer1000_inner10

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_maps_blck_outer1000_inner10-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_maps_blck_outer1000_inner10-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_blck_outer1000_inner10: MB/s](./ryml-bm-emit-style_maps_blck_outer1000_inner10-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-style_maps_blck_outer1000_inner10-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_blck_outer1000_inner10: CPU time](./ryml-bm-emit-style_maps_blck_outer1000_inner10-cmp-cpu_time_ms.png)](./ryml-bm-emit-style_maps_blck_outer1000_inner10-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                      emit benchmark: style_maps_blck_outer1000_inner10                       |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  313.15 |  40.37x | 3937.03% |          0.28 |       0.02x |     -97.52% |
| ryml.tree         |  379.42 |  48.91x | 4791.46% |          0.23 |       0.02x |     -97.96% |
| fyaml_str_reserve |   31.13 |   4.01x |  301.36% |          2.86 |       0.25x |     -75.08% |
| fyaml_str         |   31.15 |   4.02x |  301.60% |          2.85 |       0.25x |     -75.10% |
| fyaml_ostream     |   28.39 |   3.66x |  266.02% |          3.13 |       0.27x |     -72.68% |
| yamlcpp_          |    7.76 |   1.00x |    0.00% |         11.46 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

