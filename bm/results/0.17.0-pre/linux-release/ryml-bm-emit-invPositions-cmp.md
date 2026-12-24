## emit benchmark: invPositions

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-invPositions-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-invPositions-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: invPositions

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-invPositions-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-invPositions-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-invPositions: MB/s](./ryml-bm-emit-invPositions-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-invPositions-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-invPositions: CPU time](./ryml-bm-emit-invPositions-cmp-cpu_time_ms.png)](./ryml-bm-emit-invPositions-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                                 emit benchmark: invPositions                                 |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  573.89 |  79.28x | 7827.51% |         77.81 |       0.01x |     -98.74% |
| ryml.tree         |  608.95 |  84.12x | 8311.82% |         73.33 |       0.01x |     -98.81% |
| fyaml_str_reserve |   19.00 |   2.62x |  162.44% |       2350.35 |       0.38x |     -61.90% |
| fyaml_str         |   18.49 |   2.55x |  155.42% |       2414.92 |       0.39x |     -60.85% |
| fyaml_ostream     |   18.11 |   2.50x |  150.19% |       2465.48 |       0.40x |     -60.03% |
| yamlcpp_          |    7.24 |   1.00x |    0.00% |       6168.27 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

