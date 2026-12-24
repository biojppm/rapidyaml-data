## emit benchmark: style_maps_blck_outer1000_inner1000

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_maps_blck_outer1000_inner1000-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_maps_blck_outer1000_inner1000-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_maps_blck_outer1000_inner1000

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_maps_blck_outer1000_inner1000-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_maps_blck_outer1000_inner1000-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_blck_outer1000_inner1000: MB/s](./ryml-bm-emit-style_maps_blck_outer1000_inner1000-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-style_maps_blck_outer1000_inner1000-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_blck_outer1000_inner1000: CPU time](./ryml-bm-emit-style_maps_blck_outer1000_inner1000-cmp-cpu_time_ms.png)](./ryml-bm-emit-style_maps_blck_outer1000_inner1000-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                     emit benchmark: style_maps_blck_outer1000_inner1000                      |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  390.64 |  58.05x | 5705.05% |         27.60 |       0.02x |     -98.28% |
| ryml.tree         |  435.83 |  64.77x | 6376.54% |         24.73 |       0.02x |     -98.46% |
| fyaml_str_reserve |   17.74 |   2.64x |  163.63% |        607.65 |       0.38x |     -62.07% |
| fyaml_str         |   16.90 |   2.51x |  151.19% |        637.74 |       0.40x |     -60.19% |
| fyaml_ostream     |   16.45 |   2.44x |  144.44% |        655.36 |       0.41x |     -59.09% |
| yamlcpp_          |    6.73 |   1.00x |    0.00% |       1601.95 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

