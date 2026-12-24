## emit benchmark: flow

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-flow-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-flow-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: flow

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-flow-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-flow-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-flow: MB/s](./ryml-bm-emit-flow-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-flow-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-flow: CPU time](./ryml-bm-emit-flow-cmp-cpu_time_ms.png)](./ryml-bm-emit-flow-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                                      emit benchmark: flow                                     |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         |  707.49 | 132.64x | 13164.43% |         48.97 |       0.01x |     -99.25% |
| ryml.tree         |  600.68 | 112.62x | 11161.75% |         57.67 |       0.01x |     -99.11% |
| fyaml_str_reserve |   23.40 |   4.39x |   338.68% |       1480.61 |       0.23x |     -77.20% |
| fyaml_str         |   23.95 |   4.49x |   348.99% |       1446.61 |       0.22x |     -77.73% |
| fyaml_ostream     |   22.72 |   4.26x |   325.89% |       1525.08 |       0.23x |     -76.52% |
| yamlcpp_          |    5.33 |   1.00x |     0.00% |       6495.17 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```

