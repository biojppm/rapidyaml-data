## emit benchmark: travis

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-travis-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-travis-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: travis

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-travis-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-travis-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-travis: MB/s](./ryml-bm-emit-travis-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-travis-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-travis: CPU time](./ryml-bm-emit-travis-cmp-cpu_time_ms.png)](./ryml-bm-emit-travis-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                                     emit benchmark: travis                                    |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         | 1250.23 | 106.87x | 10586.88% |          0.00 |       0.01x |     -99.06% |
| ryml.tree         | 1546.21 | 132.17x | 13116.83% |          0.00 |       0.01x |     -99.24% |
| fyaml_str_reserve |   66.08 |   5.65x |   464.82% |          0.06 |       0.18x |     -82.30% |
| fyaml_str         |   65.93 |   5.64x |   463.54% |          0.06 |       0.18x |     -82.26% |
| fyaml_ostream     |   63.17 |   5.40x |   439.94% |          0.06 |       0.19x |     -81.48% |
| yamlcpp_          |   11.70 |   1.00x |     0.00% |          0.35 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```

