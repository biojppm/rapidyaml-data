## emit benchmark: hash-early

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-hash-early-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-hash-early-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: hash-early

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-hash-early-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-hash-early-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-hash-early: MB/s](./ryml-bm-emit-hash-early-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-hash-early-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-hash-early: CPU time](./ryml-bm-emit-hash-early-cmp-cpu_time_ms.png)](./ryml-bm-emit-hash-early-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                                   emit benchmark: hash-early                                  |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         |  960.71 | 122.14x | 12113.54% |          0.62 |       0.01x |     -99.18% |
| ryml.tree         | 1204.30 | 153.10x | 15210.32% |          0.50 |       0.01x |     -99.35% |
| fyaml_str_reserve |   44.30 |   5.63x |   463.25% |         13.52 |       0.18x |     -82.25% |
| fyaml_str         |   44.57 |   5.67x |   466.66% |         13.44 |       0.18x |     -82.35% |
| fyaml_ostream     |   43.18 |   5.49x |   449.00% |         13.87 |       0.18x |     -81.79% |
| yamlcpp_          |    7.87 |   1.00x |     0.00% |         76.16 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```

