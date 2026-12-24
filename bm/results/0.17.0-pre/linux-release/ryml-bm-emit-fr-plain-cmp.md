## emit benchmark: fr-plain

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-fr-plain-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-fr-plain-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: fr-plain

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-fr-plain-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-fr-plain-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-fr-plain: MB/s](./ryml-bm-emit-fr-plain-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-fr-plain-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-fr-plain: CPU time](./ryml-bm-emit-fr-plain-cmp-cpu_time_ms.png)](./ryml-bm-emit-fr-plain-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                                    emit benchmark: fr-plain                                   |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         |  955.04 | 122.24x | 12123.72% |          0.18 |       0.01x |     -99.18% |
| ryml.tree         | 1148.97 | 147.06x | 14605.93% |          0.15 |       0.01x |     -99.32% |
| fyaml_str_reserve |   40.17 |   5.14x |   414.11% |          4.25 |       0.19x |     -80.55% |
| fyaml_str         |   39.94 |   5.11x |   411.24% |          4.27 |       0.20x |     -80.44% |
| fyaml_ostream     |   39.47 |   5.05x |   405.22% |          4.33 |       0.20x |     -80.21% |
| yamlcpp_          |    7.81 |   1.00x |     0.00% |         21.85 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```

